import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;
import javax.tools.Diagnostic;
import javax.tools.DiagnosticCollector;
import javax.tools.JavaCompiler;
import javax.tools.JavaFileObject;
import javax.tools.ToolProvider;

/**
 * O compilador de Java, que fica aberto porque o que demora é abri-lo. Cada linha da entrada é um
 * pedido, "fonte[tab]pasta das classes", e a resposta é uma linha de JSON com a lista de erros.
 */
final class Compilador {
    private static final JavaCompiler JAVAC = ToolProvider.getSystemJavaCompiler();

    private Compilador() {}

    public static void main(String[] argumentos) throws IOException {
        var pedidos = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        var respostas = new PrintStream(System.out, true, StandardCharsets.UTF_8);
        for (String pedido; (pedido = pedidos.readLine()) != null; ) {
            String[] campos = pedido.split("\t");
            respostas.println(compilar(Path.of(campos[0]), campos[1]));
        }
    }

    private static String compilar(Path fonte, String classes) throws IOException {
        var coletor = new DiagnosticCollector<JavaFileObject>();
        try (var arquivos = JAVAC.getStandardFileManager(coletor, Locale.ENGLISH, StandardCharsets.UTF_8)) {
            // O -g guarda os nomes das variáveis, que aparecem na mensagem de NullPointerException.
            var opcoes = List.of("-d", classes, "-cp", classes, "-g", "-proc:none", "-Xlint:none");
            JAVAC.getTask(null, arquivos, coletor, opcoes, null, arquivos.getJavaFileObjects(fonte)).call();
        }
        return coletor.getDiagnostics().stream()
                .filter(d -> d.getKind() == Diagnostic.Kind.ERROR)
                .map(Compilador::converter)
                .collect(Collectors.joining(",", "[", "]"));
    }

    private static String converter(Diagnostic<?> d) {
        // java.util.List -> List
        String mensagem = d.getMessage(Locale.ENGLISH).replaceAll("\\bjava\\.(?:[a-z]+\\.)+(?=[A-Z])", "");
        return "{\"codigo\":%s,\"mensagem\":%s,\"linha\":%d,\"coluna\":%d}".formatted(
                texto(d.getCode().replace("compiler.err.", "")), texto(mensagem),
                Math.max(0, d.getLineNumber()), Math.max(0, d.getColumnNumber()));
    }

    private static String texto(String s) {
        var json = new StringBuilder("\"");
        for (char c : s.toCharArray()) {
            if (c == '"' || c == '\\') json.append('\\').append(c);
            else if (c < ' ') json.append("\\u%04x".formatted((int) c));
            else json.append(c);
        }
        return json.append('"').toString();
    }
}
