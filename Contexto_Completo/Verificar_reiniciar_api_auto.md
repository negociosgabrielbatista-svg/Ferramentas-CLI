Código Revisado: A Versão de Especialista
Abaixo está uma função PowerShell mais robusta, limpa e flexível, que aborda todas as limitações acima. Esta é a versão que eu recomendaria para um uso sério no dia a dia.

Ela usa recursos mais avançados do PowerShell para ser mais "inteligente" e se comportar exatamente como o comando gemini original, mas com a camada de resiliência por cima.

PowerShell

# =================================================================
# Função Robusta para Executar o Gemini CLI com Retries Automáticos
# Versão: 2.0.0
# Autor: Gemini (Análise de Especialista)
# =================================================================

function gemini-retry {
    # [CmdletBinding()] habilita funcionalidades avançadas de cmdlet
    [CmdletBinding()]
    param (
        # Parâmetros para controlar a lógica de retry
        [int]$MaxRetries = 3,
        [int]$BaseDelaySeconds = 2,

        # [ValueFromRemainingArguments] é a "mágica" que permite
        # que todos os outros argumentos (como prompts e flags) sejam
        # passados diretamente para o comando gemini.
        [Parameter(ValueFromRemainingArguments=$true)]
        $Arguments
    )

    # Captura qualquer entrada vinda do pipe (ex: cat arquivo.txt | ...)
    $PipedInput = $input | Out-String

    # Loop de tentativas
    for ($attempt = 1; $attempt -le $MaxRetries; $attempt++) {
        try {
            Write-Host "➡️ Tentativa $attempt de $MaxRetries..." -ForegroundColor Yellow

            # Prepara a execução do comando. Se houver entrada do pipe,
            # ela será enviada para o gemini.exe.
            # Todos os argumentos ($Arguments) são passados no final.
            if ($PipedInput) {
                # Executa o comando e redireciona o fluxo de erro (2) para o de sucesso (1)
                # O & é o operador de chamada, necessário para executar comandos com argumentos
                $output = & gemini $Arguments 2>&1 < $PipedInput
            }
            else {
                $output = & gemini $Arguments 2>&1
            }
            
            # Verificação de Erro Inteligente: Procura por mensagens de erro comuns na saída
            if ($output -match "\[API Error\]" -or $output -match "Error:") {
                # Força um erro para acionar o bloco 'catch'
                throw "Erro de API detectado na saída: $output"
            }

            # Se chegou aqui, tudo deu certo. Imprime a saída e encerra.
            Write-Output $output
            Write-Host "✅ Sucesso na tentativa $attempt!" -ForegroundColor Green
            return

        }
        catch {
            # O bloco 'catch' é acionado se o comando falhar ou se nós forçamos um erro
            Write-Host "❌ Falha na tentativa $attempt." -ForegroundColor Red
            Write-Host "   Motivo: $($_.Exception.Message)" -ForegroundColor Gray

            if ($attempt -lt $MaxRetries) {
                # Espera Exponencial (Exponential Backoff): 2s, 4s, 8s...
                # Isso evita sobrecarregar a API após falhas seguidas.
                $delay = [math]::Pow($BaseDelaySeconds, $attempt)
                Write-Host "⏳ Aguardando $delay segundos..."
                Start-Sleep -Seconds $delay
            }
        }
    }

    # Se todas as tentativas falharam
    Write-Host "⛔ Falha final após $MaxRetries tentativas." -ForegroundColor DarkRed
    # Considerar sair com um código de erro para automações
    # exit 1
}

# (Opcional) Cria um alias mais curto para a função
Set-Alias -Name gmr -Value gemini-retry

Como Instalar e Usar a Nova Versão
Abra seu perfil do PowerShell:
No seu terminal, digite notepad $PROFILE.

Cole o código:
Apague qualquer versão antiga da função gemini-retry e cole este novo código especialista no arquivo.

Salve e Feche o arquivo de texto.

Reinicie o Terminal:
Feche e abra novamente seu terminal ou o VS Code para que as novas alterações sejam carregadas.

Exemplos de Uso (Demonstrando o Poder)
Agora você tem um comando gemini-retry (e o atalho gmr) que é tão flexível quanto o original.

Uso simples (com prompt e um atalho):

PowerShell

gmr "Qual a capital do Brasil?"
Com pipe e passando um parâmetro --json:

PowerShell

cat C:\caminho\para\seu\arquivo.js | gmr "Refatore este código JavaScript" --json
Com múltiplas linhas e especificando o modelo:

PowerShell

gmr "Crie um script em python que lista todos os arquivos de um diretório" --multiline -m "gemini-1.5-flash"
Esta abordagem é significativamente mais resiliente e profissional, garantindo que você possa confiar na sua ferramenta para executar mesmo com pequenas instabilidades na API e sem perder a flexibilidade do comando original.