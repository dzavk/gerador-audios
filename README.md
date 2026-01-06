# Gerador de Narração - Edge TTS + Claude AI

Gerador de narração de textos usando o Microsoft Edge Text-to-Speech (TTS) com integração opcional da API Claude para geração e processamento de textos com IA.

## 🌟 Características

### Gerador Básico (narrador.py)
- ✅ Vozes naturais em português do Brasil e Portugal
- ✅ Controle de velocidade, volume e tom
- ✅ Suporte a arquivos de texto
- ✅ Interface de linha de comando simples
- ✅ Saída em formato MP3

### Gerador com IA (gerador_ia.py) 🤖
- ✅ Integração com Claude API para gerar textos
- ✅ Processamento de textos existentes com IA
- ✅ Resumo, tradução, simplificação automática
- ✅ Criação de histórias, roteiros e conteúdo criativo
- ✅ Conversão automática texto→áudio
- ✅ Salva texto gerado + áudio

## 📦 Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd gerador-audios
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. **(Opcional) Para usar o gerador com IA:**

   a. Obtenha uma API key da Anthropic em: https://console.anthropic.com/settings/keys

   b. Crie um arquivo `.env` no diretório do projeto:
   ```bash
   cp .env.example .env
   ```

   c. Edite o arquivo `.env` e adicione sua chave:
   ```
   ANTHROPIC_API_KEY=sua_chave_aqui
   ```

## 🚀 Uso

Há duas formas de usar o gerador:

1. **`narrador.py`** - Converte textos existentes em áudio
2. **`gerador_ia.py`** - Usa IA para gerar/processar textos e depois converte em áudio

---

## 📖 Modo 1: Gerador Básico (narrador.py)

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

---

## 🤖 Modo 2: Gerador com IA (gerador_ia.py)

O gerador com IA combina o poder do Claude para gerar/processar textos com a conversão em áudio do Edge TTS.

### Gerar Texto e Narrar

**Criar história:**
```bash
python gerador_ia.py -p "Escreva uma história curta sobre um robô que aprende a sentir emoções" -o historia.mp3
```

**Criar roteiro de podcast:**
```bash
python gerador_ia.py -p "Crie um roteiro de podcast sobre inteligência artificial" -o podcast.mp3 -v franciscaF
```

**Explicação educacional:**
```bash
python gerador_ia.py -p "Explique o que é blockchain de forma simples para iniciantes" -o blockchain.mp3
```

### Processar Texto Existente e Narrar

**Resumir artigo:**
```bash
python gerador_ia.py -f artigo.txt -i "Resuma este artigo em 3 parágrafos principais" -o resumo.mp3
```

**Traduzir texto:**
```bash
python gerador_ia.py -f texto_ingles.txt -i "Traduza para português brasileiro" -o traducao.mp3
```

**Simplificar texto técnico:**
```bash
python gerador_ia.py -f documento_tecnico.txt -i "Simplifique para linguagem leiga" -o simples.mp3
```

### Opções Avançadas do Gerador IA

**Usar modelo específico:**
```bash
python gerador_ia.py -p "Crie um poema sobre o mar" -o poema.mp3 --modelo claude-opus-4-5-20251101
```

**Controlar criatividade (temperatura):**
```bash
# Mais criativo
python gerador_ia.py -p "Invente uma história surreal" -o criativo.mp3 --temperatura 1.5

# Mais focado/preciso
python gerador_ia.py -p "Explique física quântica" -o preciso.mp3 --temperatura 0.3
```

**System prompt personalizado:**
```bash
python gerador_ia.py -p "Fale sobre IA" -o ia.mp3 --system "Você é um professor que usa humor para ensinar"
```

**Controlar tamanho do texto:**
```bash
python gerador_ia.py -p "Escreva sobre tecnologia" -o tech.mp3 --max-tokens 8000
```

**Combinar IA + ajustes de voz:**
```bash
python gerador_ia.py -p "Crie uma meditação guiada" -o meditacao.mp3 -v giuliaF -s -20% -p2 -5Hz
```

### Parâmetros do Gerador IA

| Parâmetro | Descrição | Exemplo |
|-----------|-----------|---------|
| `-p, --prompt` | Prompt para gerar texto | `-p "Crie uma história"` |
| `-f, --arquivo` | Arquivo para processar | `-f artigo.txt` |
| `-i, --instrucoes` | Instruções para processar arquivo | `-i "Resuma em 3 parágrafos"` |
| `-o, --output` | Arquivo de saída | `-o audio.mp3` |
| `--modelo` | Modelo Claude | `--modelo claude-sonnet-4-5-20250929` |
| `--max-tokens` | Máximo de tokens | `--max-tokens 4000` |
| `--temperatura` | Criatividade (0-1.5) | `--temperatura 1.0` |
| `--system` | System prompt | `--system "Você é um poeta"` |
| `-v, --voz` | Voz Edge TTS | `-v franciscaF` |
| `-s, --velocidade` | Velocidade | `-s +10%` |
| `-vol, --volume` | Volume | `-vol +20%` |
| `-p2, --pitch` | Tom da voz | `-p2 -5Hz` |
| `--no-save-text` | Não salvar texto gerado | `--no-save-text` |

### 📝 Exemplos Completos

Veja o arquivo `exemplos_prompts.md` para mais de 20 exemplos de uso do gerador com IA!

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

## 💻 Uso como Biblioteca Python

### Gerador Básico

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

### Gerador com IA

```python
import asyncio
from gerador_ia import GeradorNarracaoIA

async def exemplo_ia():
    # Criar gerador com IA
    gerador = GeradorNarracaoIA(
        modelo='claude-sonnet-4-5-20250929',
        voz='franciscaF',
        velocidade='+10%'
    )

    # Gerar texto com IA e narrar
    texto = await gerador.gerar_audio_de_prompt(
        "Escreva uma história curta sobre amizade",
        "historia.mp3"
    )

    # Processar arquivo e narrar
    await gerador.processar_arquivo_e_narrar(
        "artigo.txt",
        "resumo.mp3",
        "Resuma este artigo em 2 parágrafos"
    )

# Executar
asyncio.run(exemplo_ia())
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

## 📋 Requisitos

- Python 3.7+
- edge-tts 6.1.9+
- anthropic 0.39.0+ (apenas para gerador_ia.py)
- python-dotenv 1.0.0+ (apenas para gerador_ia.py)

## Licença

MIT License

## Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## Suporte

Para reportar problemas ou sugerir melhorias, abra uma issue no repositório.
