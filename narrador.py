#!/usr/bin/env python3
"""
Gerador de Narração usando Edge TTS
Converte texto em áudio usando as vozes do Microsoft Edge TTS
"""
import asyncio
import edge_tts
import argparse
import os
from pathlib import Path


class GeradorNarracao:
    """Classe para gerar narração de textos usando Edge TTS"""

    # Vozes em português do Brasil
    VOZES_PT_BR = {
        'antonioM': 'pt-BR-AntonioNeural',      # Voz masculina
        'franciscaF': 'pt-BR-FranciscaNeural',  # Voz feminina
        'fabioM': 'pt-BR-FabioNeural',          # Voz masculina alternativa
        'giuliaF': 'pt-BR-GiuliaNeural',        # Voz feminina alternativa
    }

    # Vozes em português de Portugal
    VOZES_PT_PT = {
        'duarteM': 'pt-PT-DuarteNeural',        # Voz masculina
        'raquelF': 'pt-PT-RaquelNeural',        # Voz feminina
    }

    def __init__(self, voz='antonioM', velocidade='+0%', volume='+0%', pitch='+0Hz'):
        """
        Inicializa o gerador de narração

        Args:
            voz: Nome da voz a ser usada (padrão: antonioM)
            velocidade: Velocidade da fala (ex: '+20%', '-10%')
            volume: Volume do áudio (ex: '+50%', '-25%')
            pitch: Tom da voz (ex: '+5Hz', '-5Hz')
        """
        self.voz = self._obter_voz_completa(voz)
        self.velocidade = velocidade
        self.volume = volume
        self.pitch = pitch

    def _obter_voz_completa(self, voz):
        """Obtém o nome completo da voz a partir do apelido"""
        todas_vozes = {**self.VOZES_PT_BR, **self.VOZES_PT_PT}
        return todas_vozes.get(voz, voz)

    async def gerar_audio(self, texto, arquivo_saida):
        """
        Gera arquivo de áudio a partir do texto

        Args:
            texto: Texto a ser narrado
            arquivo_saida: Caminho do arquivo de saída (.mp3)
        """
        # Cria o diretório de saída se não existir
        Path(arquivo_saida).parent.mkdir(parents=True, exist_ok=True)

        # Cria a comunicação TTS
        communicate = edge_tts.Communicate(
            texto,
            self.voz,
            rate=self.velocidade,
            volume=self.volume,
            pitch=self.pitch
        )

        # Salva o áudio
        await communicate.save(arquivo_saida)
        print(f"✓ Áudio gerado com sucesso: {arquivo_saida}")

    async def gerar_de_arquivo(self, arquivo_texto, arquivo_saida):
        """
        Gera áudio a partir de um arquivo de texto

        Args:
            arquivo_texto: Caminho do arquivo de texto
            arquivo_saida: Caminho do arquivo de saída (.mp3)
        """
        with open(arquivo_texto, 'r', encoding='utf-8') as f:
            texto = f.read()

        await self.gerar_audio(texto, arquivo_saida)

    @staticmethod
    def listar_vozes():
        """Lista todas as vozes disponíveis em português"""
        print("\n=== Vozes Português do Brasil ===")
        for apelido, voz in GeradorNarracao.VOZES_PT_BR.items():
            tipo = "Masculina" if "M" in apelido else "Feminina"
            print(f"  {apelido:15} -> {voz:30} ({tipo})")

        print("\n=== Vozes Português de Portugal ===")
        for apelido, voz in GeradorNarracao.VOZES_PT_PT.items():
            tipo = "Masculina" if "M" in apelido else "Feminina"
            print(f"  {apelido:15} -> {voz:30} ({tipo})")
        print()


async def main():
    """Função principal"""
    parser = argparse.ArgumentParser(
        description='Gerador de Narração usando Edge TTS',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  %(prog)s -t "Olá, mundo!" -o ola.mp3
  %(prog)s -f texto.txt -o narracao.mp3 -v franciscaF
  %(prog)s -f texto.txt -o narracao.mp3 -s +20%% -vol +50%%
  %(prog)s --listar-vozes
        """
    )

    parser.add_argument('-t', '--texto', help='Texto a ser narrado')
    parser.add_argument('-f', '--arquivo', help='Arquivo de texto a ser narrado')
    parser.add_argument('-o', '--output', help='Arquivo de saída (.mp3)', default='narracao.mp3')
    parser.add_argument('-v', '--voz', help='Voz a ser usada (padrão: antonioM)', default='antonioM')
    parser.add_argument('-s', '--velocidade', help='Velocidade da fala (ex: +20%%, -10%%)', default='+0%')
    parser.add_argument('-vol', '--volume', help='Volume do áudio (ex: +50%%, -25%%)', default='+0%')
    parser.add_argument('-p', '--pitch', help='Tom da voz (ex: +5Hz, -5Hz)', default='+0Hz')
    parser.add_argument('--listar-vozes', action='store_true', help='Lista todas as vozes disponíveis')

    args = parser.parse_args()

    # Lista vozes se solicitado
    if args.listar_vozes:
        GeradorNarracao.listar_vozes()
        return

    # Validação de entrada
    if not args.texto and not args.arquivo:
        parser.error("É necessário fornecer --texto ou --arquivo")

    # Cria o gerador
    gerador = GeradorNarracao(
        voz=args.voz,
        velocidade=args.velocidade,
        volume=args.volume,
        pitch=args.pitch
    )

    # Gera o áudio
    if args.texto:
        await gerador.gerar_audio(args.texto, args.output)
    else:
        await gerador.gerar_de_arquivo(args.arquivo, args.output)


if __name__ == '__main__':
    asyncio.run(main())
