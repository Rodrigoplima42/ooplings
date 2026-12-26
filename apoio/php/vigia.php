<?php
// Roda um exercício em um processo só dele e, se algo o interromper, anota o que foi.
// Uso: php vigia.php <exercício> <arquivo onde anotar>

namespace Ooplings;

final class Vigia
{
    private const FATAIS = E_ERROR | E_PARSE | E_CORE_ERROR | E_COMPILE_ERROR;

    private static string $relatorio;
    private static bool $acabou = false;

    public static function comecar(string $relatorio): void
    {
        self::$relatorio = $relatorio;
        set_error_handler(self::avisou(...));
        set_exception_handler(self::caiu(...));
        register_shutdown_function(self::terminou(...));
    }

    public static function chegouAoFim(): void
    {
        self::$acabou = true;
    }

    /** O PHP só avisaria e seguiria em frente. Aqui, o primeiro aviso já encerra o programa. */
    private static function avisou(int $nivel, string $mensagem, string $arquivo, int $linha): bool
    {
        if (!(error_reporting() & $nivel)) return false; // silenciado com @
        $nome = match ($nivel) {
            E_DEPRECATED, E_USER_DEPRECATED => "Deprecated",
            E_NOTICE, E_USER_NOTICE => "Notice",
            default => "Warning",
        };
        $rastro = debug_backtrace(DEBUG_BACKTRACE_IGNORE_ARGS);
        self::anotar("aviso", $nome, $mensagem, [["file" => $arquivo, "line" => $linha], ...$rastro]);
        exit(1);
    }

    private static function caiu(\Throwable $erro): void
    {
        $local = ["file" => $erro->getFile(), "line" => $erro->getLine()];
        $tipo = $erro instanceof \ParseError ? "leitura" : "erro";
        self::anotar($tipo, $erro::class, $erro->getMessage(), [$local, ...$erro->getTrace()]);
        exit(1);
    }

    private static function terminou(): void
    {
        if (self::$acabou) return;
        $erro = error_get_last();
        if ($erro !== null && ($erro["type"] & self::FATAIS)) {
            $tipo = $erro["type"] === E_ERROR ? "erro" : "leitura";
            self::anotar($tipo, "Fatal error", $erro["message"], [$erro]);
        } else {
            self::anotar("exit", "exit", "o programa acabou antes da última linha", []);
        }
    }

    private static function anotar(string $tipo, string $nome, string $mensagem, array $rastro): void
    {
        self::$acabou = true;
        $locais = array_map(fn($passo) => [$passo["file"] ?? "", $passo["line"] ?? 0], $rastro);
        $relato = ["tipo" => $tipo, "nome" => $nome, "mensagem" => $mensagem, "locais" => $locais];
        file_put_contents(self::$relatorio, json_encode($relato, JSON_INVALID_UTF8_SUBSTITUTE));
    }
}

Vigia::comecar($argv[2]);
require $argv[1];
Vigia::chegouAoFim();
