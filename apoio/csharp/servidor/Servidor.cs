using System.Globalization;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.RegularExpressions;
using System.Xml.Linq;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.Emit;
using Microsoft.CodeAnalysis.Text;

// O compilador de C#, que fica aberto porque o que demora é abri-lo. Cada linha da entrada é um
// pedido, "fonte[tab]dll", e a resposta é uma linha de JSON com a lista de erros.
// Uso: Servidor <raiz do ooplings>
var compilador = new Compilador(args[0]);
var json = new JsonSerializerOptions { Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping };
Console.OutputEncoding = new UTF8Encoding(encoderShouldEmitUTF8Identifier: false);
while (Console.ReadLine() is string pedido)
{
    string[] campos = pedido.Split('\t');
    Console.WriteLine(JsonSerializer.Serialize(compilador.Compilar(campos[0], campos[1]), json));
}

sealed record Erro(string codigo, string mensagem, int linha, int coluna);

sealed partial class Compilador
{
    /// <summary>Os mesmos que o .NET põe sozinho em um projeto novo.</summary>
    private const string UsingsImplicitos = """
        global using System;
        global using System.Collections.Generic;
        global using System.IO;
        global using System.Linq;
        global using System.Net.Http;
        global using System.Threading;
        global using System.Threading.Tasks;
        """;

    private static readonly CultureInfo Portugues = CultureInfo.GetCultureInfo("pt-BR");

    private readonly SyntaxTree[] apoio;
    private readonly MetadataReference[] referencias;
    private readonly CSharpCompilationOptions opcoes;

    public Compilador(string raiz)
    {
        apoio = [
            CSharpSyntaxTree.ParseText(UsingsImplicitos, encoding: Encoding.UTF8),
            Ler(Path.Combine(raiz, "apoio/csharp/Vigia.cs")),
        ];

        string runtime = RuntimeEnvironment.GetRuntimeDirectory();
        referencias = ((string)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES")!)
            .Split(Path.PathSeparator)
            .Where(dll => dll.StartsWith(runtime))
            .Select(dll => (MetadataReference)MetadataReference.CreateFromFile(dll))
            .ToArray();

        var reprovam = XDocument.Load(Path.Combine(raiz, "Directory.Build.props"))
            .Descendants("WarningsAsErrors").Single().Value
            .Split(';', StringSplitOptions.TrimEntries | StringSplitOptions.RemoveEmptyEntries);
        opcoes = new CSharpCompilationOptions(OutputKind.ConsoleApplication,
            nullableContextOptions: NullableContextOptions.Enable,
            specificDiagnosticOptions: reprovam.Select(c => KeyValuePair.Create(c, ReportDiagnostic.Error)));
    }

    public List<Erro> Compilar(string fonte, string dll)
    {
        // Com a sintaxe quebrada, os outros erros são só consequência: o dotnet também para aqui.
        var exercicio = Ler(fonte);
        var diagnosticos = exercicio.GetDiagnostics().Where(EhErro).ToList();
        if (diagnosticos.Count == 0)
        {
            var compilacao = CSharpCompilation.Create("exercicio", [exercicio, .. apoio], referencias, opcoes);
            using var codigo = File.Create(dll);
            using var simbolos = File.Create(Path.ChangeExtension(dll, ".pdb"));
            diagnosticos = compilacao
                .Emit(codigo, simbolos, options: new EmitOptions(debugInformationFormat: DebugInformationFormat.PortablePdb))
                .Diagnostics.Where(EhErro).ToList();
        }
        return diagnosticos
            .OrderBy(d => d.DefaultSeverity != DiagnosticSeverity.Error) // os avisos que reprovam vêm depois
            .ThenBy(d => d.Location.SourceSpan.Start)
            .Select(d => Converter(d, exercicio))
            .ToList();
    }

    private static SyntaxTree Ler(string arquivo) =>
        CSharpSyntaxTree.ParseText(SourceText.From(File.ReadAllText(arquivo), Encoding.UTF8), path: arquivo);

    private static bool EhErro(Diagnostic d) => d.Severity == DiagnosticSeverity.Error;

    private static Erro Converter(Diagnostic d, SyntaxTree exercicio)
    {
        var inicio = d.Location.GetLineSpan().StartLinePosition;
        bool aqui = d.Location.SourceTree == exercicio;
        string mensagem = NamespacesComuns().Replace(d.GetMessage(Portugues), "");
        return new Erro(d.Id, mensagem, aqui ? inicio.Line + 1 : 0, aqui ? inicio.Character + 1 : 0);
    }

    /// <summary>System.Collections.Generic.List -> List</summary>
    [GeneratedRegex(@"\bSystem\.(?:Collections\.Generic\.|Linq\.|Text\.|IO\.|Threading\.Tasks\.)?(?=[A-Z])")]
    private static partial Regex NamespacesComuns();
}
