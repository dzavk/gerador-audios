# Gerador de Narração - Edge TTS

Gerador de narração de textos usando o Microsoft Edge Text-to-Speech (TTS). Converte textos em áudio com vozes naturais em português.

## Características

- ✅ Vozes naturais em português do Brasil e Portugal
- ✅ Controle de velocidade, volume e tom
- ✅ Suporte a arquivos de texto
- ✅ Interface de linha de comando simples
- ✅ Saída em formato MP3

## Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd gerador-audios
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Uso

### Comandos Básicos

**Narrar um texto diretamente:**
```bash
python narrador.py -t "Olá, bem-vindo ao gerador de narração!" -o ola.mp3
```

**Narrar a partir de um arquivo:**
```bash
python narrador.py -f texto.txt -o narracao.mp3
```

**Listar todas as vozes disponíveis:**
```bash
python narrador.py --listar-vozes
```

### Opções Avançadas

**Escolher voz específica:**
```bash
# Voz feminina
python narrador.py -f texto.txt -o audio.mp3 -v franciscaF

# Voz masculina
python narrador.py -f texto.txt -o audio.mp3 -v antonioM
```

**Ajustar velocidade:**
```bash
# Mais rápido (+20%)
python narrador.py -f texto.txt -o audio.mp3 -s +20%

# Mais lento (-20%)
python narrador.py -f texto.txt -o audio.mp3 -s -20%
```

**Ajustar volume:**
```bash
# Mais alto
python narrador.py -f texto.txt -o audio.mp3 -vol +50%

# Mais baixo
python narrador.py -f texto.txt -o audio.mp3 -vol -25%
```

**Ajustar tom (pitch):**
```bash
# Tom mais agudo
python narrador.py -f texto.txt -o audio.mp3 -p +10Hz

# Tom mais grave
python narrador.py -f texto.txt -o audio.mp3 -p -10Hz
```

**Combinar múltiplas opções:**
```bash
python narrador.py -f texto.txt -o audio.mp3 -v giuliaF -s +10% -vol +25% -p +5Hz
```

## Vozes Disponíveis

### Português do Brasil
- **antonioM** - Voz masculina (padrão)
- **franciscaF** - Voz feminina
- **fabioM** - Voz masculina alternativa
- **giuliaF** - Voz feminina alternativa

### Português de Portugal
- **duarteM** - Voz masculina
- **raquelF** - Voz feminina

## Parâmetros

| Parâmetro | Descrição | Exemplo |
|-----------|-----------|---------|
| `-t, --texto` | Texto a ser narrado | `-t "Olá mundo"` |
| `-f, --arquivo` | Arquivo de texto | `-f texto.txt` |
| `-o, --output` | Arquivo de saída | `-o audio.mp3` |
| `-v, --voz` | Voz a ser usada | `-v franciscaF` |
| `-s, --velocidade` | Velocidade da fala | `-s +20%` |
| `-vol, --volume` | Volume do áudio | `-vol +50%` |
| `-p, --pitch` | Tom da voz | `-p +5Hz` |
| `--listar-vozes` | Lista vozes disponíveis | `--listar-vozes` |

## Uso como Biblioteca Python

Você também pode usar o gerador em seus próprios scripts Python:

```python
import asyncio
from narrador import GeradorNarracao

async def exemplo():
    # Criar gerador
    gerador = GeradorNarracao(
        voz='franciscaF',
        velocidade='+10%',
        volume='+20%',
        pitch='+5Hz'
    )

    # Gerar áudio de texto
    await gerador.gerar_audio(
        "Este é um exemplo de narração",
        "exemplo.mp3"
    )

    # Gerar áudio de arquivo
    await gerador.gerar_de_arquivo(
        "meu_texto.txt",
        "minha_narracao.mp3"
    )

# Executar
asyncio.run(exemplo())
```

## Exemplos de Uso

### 1. Narração de Livros
```bash
python narrador.py -f capitulo1.txt -o capitulo1.mp3 -v antonioM -s -5%
```

### 2. Notícias ou Artigos
```bash
python narrador.py -f noticia.txt -o noticia.mp3 -v franciscaF -s +15%
```

### 3. Audiolivro com Voz Feminina Suave
```bash
python narrador.py -f historia.txt -o audiolivro.mp3 -v giuliaF -s -10% -p -2Hz
```

### 4. Narração Energética para Vídeos
```bash
python narrador.py -f roteiro.txt -o narracao_video.mp3 -v fabioM -s +20% -vol +30%
```

## Requisitos

- Python 3.7+
- edge-tts 6.1.9+

## Licença

MIT License

## Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## Suporte

Para reportar problemas ou sugerir melhorias, abra uma issue no repositório.
