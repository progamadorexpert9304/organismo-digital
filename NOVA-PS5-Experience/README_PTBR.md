# NOVA — PS5 Experience Launcher para PS4

O NOVA é um aplicativo homebrew independente para PS4 feito com OpenOrbis. Ele oferece uma interface inspirada visualmente no PS5; não substitui o shell original do console.

## Funcionalidades incluídas no código

- Interface em tela cheia 1080p com fundo animado.
- Navegação pelo DualShock 4: direcional, L1/R1, X, O, triângulo e Options.
- Abas Início, Biblioteca, Mídia e Ajustes.
- Leitura de títulos PS4 por `param.sfo` em diretórios internos/externos conhecidos.
- Exibição do título e Title ID detectados.
- Tentativa de inicializar o título selecionado via `sceSystemServiceLaunchApp`.
- Nenhuma rotina para mover, excluir ou modificar dados de jogos.

## Limitações a validar no console

- O aplicativo não substitui o menu original nem muda a inicialização do PS4.
- O acesso aos diretórios e a enumeração de jogos precisam ser confirmados no firmware 13.02 com GoldHEN.
- Os cartões usam arte geométrica gerada pelo próprio app; capas reais não são carregadas nesta versão.
- Os estados de rede, bateria, áudio e alguns módulos do painel rápido são visuais. Áudio de interface ainda não está implementado.
- A ABI do serviço de lançamento e a transição para jogos precisam ser validadas no PS4 real.
- Um build bem-sucedido não é garantia de execução estável no firmware informado.

## Controles

- Direcional: navegar.
- L1/R1: trocar seção.
- X: detalhes; dentro do painel de detalhes, tenta iniciar o jogo.
- O: voltar/fechar.
- Triângulo: Biblioteca.
- Options: Central de Controle.

## Build local no Windows

1. Instale e abra Docker Desktop.
2. Extraia a pasta do projeto.
3. Abra PowerShell nessa pasta.
4. Execute:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\build.ps1
   ```

O pacote esperado tem o nome `IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg`.

## Build no GitHub Actions

O workflow `Build NOVA PS4 PKG` compila a branch `nova-ps5-experience` usando a imagem OpenOrbis e publica o artefato `NOVA-PS5-Experience-PKG` quando o build termina com sucesso.

## Instalação no PS4

Com GoldHEN carregado, use Debug Settings > Game > Package Installer para selecionar o PKG. Os nomes dos menus variam por idioma/versão. Não atualize o firmware para tentar instalar o NOVA.

Faça primeiro um teste normal do aplicativo. Não substitua arquivos do sistema.
