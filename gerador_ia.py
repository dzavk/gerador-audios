#!/usr/bin/env python3
"""
Gerador de Narração com IA usando Claude API + Edge TTS
Gera textos com Claude e converte em áudio com Edge TTS
"""
import asyncio
import argparse
import os
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic
from narrador import GeradorNarracao


class GeradorNarracaoIA:
    """Classe para gerar narração usando Claude API + Edge TTS"""

    def __init__(self, api_key=None, modelo='claude-sonnet-4-5-20250929', voz='antonioM',
                 velocidade='+0%', volume='+0%', pitch='+0Hz'):
        """
        Inicializa o gerador de narração com IA

        Args:
            api_key: Chave da API Anthropic (se None, usa ANTHROPIC_API_KEY do ambiente)
            modelo: Modelo Claude a ser usado
            voz: Voz do Edge TTS
            velocidade: Velocidade da fala
            volume: Volume do áudio
            pitch: Tom da voz
        """
        # Carrega variáveis de ambiente
        load_dotenv()

        # Configurar cliente Anthropic
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        if not self.api_key:
            raise ValueError(
                "API key não encontrada. Defina ANTHROPIC_API_KEY no arquivo .env "
                "ou passe como parâmetro."
            )

        self.client = Anthropic(api_key=self.api_key)
        self.modelo = modelo

        # Configurar gerador de narração
        self.narrador = GeradorNarracao(
            voz=voz,
            velocidade=velocidade,
            volume=volume,
            pitch=pitch
        )

    def gerar_texto(self, prompt, max_tokens=4000, temperatura=1.0, system=None):
        """
        Gera texto usando Claude API

        Args:
            prompt: Prompt para o Claude
            max_tokens: Número máximo de tokens
            temperatura: Temperatura para geração (0-1)
            system: System prompt opcional

        Returns:
            Texto gerado pelo Claude
        """
        print(f"\n🤖 Gerando texto com Claude ({self.modelo})...")

        kwargs = {
            "model": self.modelo,
            "max_tokens": max_tokens,
            "temperature": temperatura,
            "messages": [{"role": "user", "content": prompt}]
        }

        if system:
            kwargs["system"] = system

        response = self.client.messages.create(**kwargs)
        texto = response.content[0].text

        print(f"✓ Texto gerado com sucesso ({len(texto)} caracteres)")
        return texto

    async def gerar_audio_de_prompt(self, prompt, arquivo_saida, max_tokens=4000,
                                     temperatura=1.0, system=None, salvar_texto=True):
        """
        Gera texto com Claude e converte em áudio

        Args:
            prompt: Prompt para o Claude
            arquivo_saida: Caminho do arquivo de áudio (.mp3)
            max_tokens: Número máximo de tokens
            temperatura: Temperatura para geração
            system: System prompt opcional
            salvar_texto: Se True, salva o texto gerado em arquivo .txt
        """
        # Gera o texto com Claude
        texto = self.gerar_texto(prompt, max_tokens, temperatura, system)

        # Salva o texto se solicitado
        if salvar_texto:
            arquivo_texto = Path(arquivo_saida).with_suffix('.txt')
            with open(arquivo_texto, 'w', encoding='utf-8') as f:
                f.write(texto)
            print(f"✓ Texto salvo em: {arquivo_texto}")

        # Gera o áudio
        print(f"\n🎙️ Gerando narração com Edge TTS...")
        await self.narrador.gerar_audio(texto, arquivo_saida)

        return texto

    async def processar_texto_e_narrar(self, texto, arquivo_saida, instrucoes,
                                       max_tokens=4000, salvar_texto=True):
        """
        Processa um texto existente com Claude e converte em áudio

        Args:
            texto: Texto a ser processado
            arquivo_saida: Caminho do arquivo de áudio
            instrucoes: Instruções para o Claude processar o texto
            max_tokens: Número máximo de tokens
            salvar_texto: Se True, salva o texto processado
        """
        prompt = f"{instrucoes}\n\nTexto:\n{texto}"
        await self.gerar_audio_de_prompt(prompt, arquivo_saida, max_tokens, salvar_texto=salvar_texto)

    async def processar_arquivo_e_narrar(self, arquivo_entrada, arquivo_saida,
                                        instrucoes, max_tokens=4000, salvar_texto=True):
        """
        Processa um arquivo de texto com Claude e converte em áudio

        Args:
            arquivo_entrada: Arquivo de texto a ser processado
            arquivo_saida: Caminho do arquivo de áudio
            instrucoes: Instruções para o Claude
            max_tokens: Número máximo de tokens
            salvar_texto: Se True, salva o texto processado
        """
        with open(arquivo_entrada, 'r', encoding='utf-8') as f:
            texto = f.read()

        await self.processar_texto_e_narrar(texto, arquivo_saida, instrucoes,
                                           max_tokens, salvar_texto)


async def main():
    """Função principal"""
    parser = argparse.ArgumentParser(
        description='Gerador de Narração com IA (Claude + Edge TTS)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:

1. Gerar história e narrar:
   %(prog)s -p "Escreva uma história curta sobre um robô" -o historia.mp3

2. Resumir artigo e narrar:
   %(prog)s -f artigo.txt -i "Resuma este artigo em 3 parágrafos" -o resumo.mp3

3. Traduzir e narrar:
   %(prog)s -f texto_ingles.txt -i "Traduza para português" -o traducao.mp3

4. Criar roteiro de podcast:
   %(prog)s -p "Crie um roteiro de podcast sobre IA" -o podcast.mp3 -v franciscaF

5. Simplificar texto técnico:
   %(prog)s -f texto_tecnico.txt -i "Simplifique para linguagem leiga" -o simples.mp3
        """
    )

    # Argumentos principais
    parser.add_argument('-p', '--prompt', help='Prompt para gerar texto')
    parser.add_argument('-f', '--arquivo', help='Arquivo de texto para processar')
    parser.add_argument('-i', '--instrucoes', help='Instruções para processar o texto')
    parser.add_argument('-o', '--output', help='Arquivo de saída (.mp3)', default='narracao_ia.mp3')

    # Configurações do Claude
    parser.add_argument('--modelo', help='Modelo Claude', default='claude-sonnet-4-5-20250929')
    parser.add_argument('--max-tokens', type=int, help='Máximo de tokens', default=4000)
    parser.add_argument('--temperatura', type=float, help='Temperatura (0-1)', default=1.0)
    parser.add_argument('--system', help='System prompt para o Claude')

    # Configurações de voz
    parser.add_argument('-v', '--voz', help='Voz Edge TTS', default='antonioM')
    parser.add_argument('-s', '--velocidade', help='Velocidade da fala', default='+0%')
    parser.add_argument('-vol', '--volume', help='Volume do áudio', default='+0%')
    parser.add_argument('-p2', '--pitch', help='Tom da voz', default='+0Hz')

    # Outras opções
    parser.add_argument('--no-save-text', action='store_true',
                       help='Não salvar o texto gerado')
    parser.add_argument('--listar-vozes', action='store_true',
                       help='Lista vozes disponíveis')

    args = parser.parse_args()

    # Lista vozes se solicitado
    if args.listar_vozes:
        GeradorNarracao.listar_vozes()
        return

    # Validação
    if not args.prompt and not args.arquivo:
        parser.error("É necessário fornecer --prompt ou --arquivo")

    if args.arquivo and not args.instrucoes:
        parser.error("Ao usar --arquivo, é necessário fornecer --instrucoes")

    try:
        # Cria o gerador
        gerador = GeradorNarracaoIA(
            modelo=args.modelo,
            voz=args.voz,
            velocidade=args.velocidade,
            volume=args.volume,
            pitch=args.pitch
        )

        # Gera narração
        if args.prompt:
            await gerador.gerar_audio_de_prompt(
                args.prompt,
                args.output,
                max_tokens=args.max_tokens,
                temperatura=args.temperatura,
                system=args.system,
                salvar_texto=not args.no_save_text
            )
        else:
            await gerador.processar_arquivo_e_narrar(
                args.arquivo,
                args.output,
                args.instrucoes,
                max_tokens=args.max_tokens,
                salvar_texto=not args.no_save_text
            )

        print(f"\n✅ Processo concluído!")
        print(f"   Áudio: {args.output}")
        if not args.no_save_text:
            print(f"   Texto: {Path(args.output).with_suffix('.txt')}")

    except ValueError as e:
        print(f"\n❌ Erro de configuração: {e}")
        print("\nConfigure sua API key:")
        print("  1. Crie um arquivo .env no diretório do projeto")
        print("  2. Adicione: ANTHROPIC_API_KEY=sua_chave_aqui")
        exit(1)
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        exit(1)


if __name__ == '__main__':
    asyncio.run(main())
