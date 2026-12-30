"""Constants for the OpenAI Whisper Cloud integration."""

from typing import Final

DOMAIN: Final = "openai_whisper_cloud"

# Config entry data keys
CONF_PROVIDER_TYPE: Final = "provider_type"
CONF_BASE_URL: Final = "base_url"
CONF_FILE_FIELD: Final = "file_field"

# Options keys
CONF_LANGUAGE: Final = "language"
CONF_PROMPT: Final = "prompt"
CONF_STREAMING: Final = "streaming_upload"
CONF_TEMPERATURE: Final = "temperature"

# Language override values. "home_assistant" keeps the language passed by the
# Home Assistant STT pipeline, "auto" forces automatic language detection.
LANGUAGE_USE_HOME_ASSISTANT: Final = "home_assistant"
LANGUAGE_AUTO: Final = "auto"

# Defaults
DEFAULT_NAME: Final = "Whisper Cloud"
DEFAULT_TEMPERATURE: Final = 0.0
DEFAULT_PROMPT: Final = ""
DEFAULT_STREAMING: Final = True
DEFAULT_LANGUAGE: Final = LANGUAGE_USE_HOME_ASSISTANT
DEFAULT_CUSTOM_NAME: Final = "Custom Whisper"
DEFAULT_CUSTOM_MODEL: Final = "whisper-1"

# Networking
REQUEST_TIMEOUT: Final = 30
TRANSCRIPTION_TIMEOUT: Final = 60
WAV_HEADER_SIZE_BYTES: Final = 44
MAX_AUDIO_SIZE_BYTES: Final = int(24.5 * 1024 * 1024)
# Xiaomi MiMo accepts at most 10 MB of *encoded* audio. Base64 inflates
# the payload by 4/3, and the WAV header must fit within the same limit.
MIMO_MAX_ENCODED_AUDIO_BYTES: Final = 10 * 1024 * 1024
MIMO_MAX_AUDIO_BYTES: Final = (
    MIMO_MAX_ENCODED_AUDIO_BYTES // 4
) * 3 - WAV_HEADER_SIZE_BYTES

# Config entry version this release migrates to
CONFIG_VERSION: Final = 2
CONFIG_MINOR_VERSION: Final = 1

SUPPORTED_LANGUAGES: Final = [
    "af",
    "ar",
    "hy",
    "az",
    "be",
    "bs",
    "bg",
    "ca",
    "zh",
    "zh-cn",
    "zh-tw",
    "zh-hk",
    "hr",
    "cs",
    "da",
    "nl",
    "en",
    "et",
    "fi",
    "fr",
    "gl",
    "de",
    "el",
    "he",
    "hi",
    "hu",
    "is",
    "id",
    "it",
    "ja",
    "kn",
    "kk",
    "ko",
    "lv",
    "lt",
    "mk",
    "ms",
    "mr",
    "mi",
    "ne",
    "no",
    "fa",
    "pl",
    "pt",
    "ro",
    "ru",
    "sr",
    "sk",
    "sl",
    "es",
    "sw",
    "sv",
    "tl",
    "ta",
    "th",
    "tr",
    "uk",
    "ur",
    "vi",
    "cy",
]

# Display names for the language selector choices.
LANGUAGE_ENGLISH_NAMES: Final[dict[str, str]] = {
    "af": "Afrikaans",
    "ar": "Arabic",
    "hy": "Armenian",
    "az": "Azerbaijani",
    "be": "Belarusian",
    "bs": "Bosnian",
    "bg": "Bulgarian",
    "ca": "Catalan",
    "zh": "Chinese",
    "zh-cn": "Chinese (Simplified)",
    "zh-tw": "Chinese (Traditional)",
    "zh-hk": "Chinese (Hong Kong)",
    "hr": "Croatian",
    "cs": "Czech",
    "da": "Danish",
    "nl": "Dutch",
    "en": "English",
    "et": "Estonian",
    "fi": "Finnish",
    "fr": "French",
    "gl": "Galician",
    "de": "German",
    "el": "Greek",
    "he": "Hebrew",
    "hi": "Hindi",
    "hu": "Hungarian",
    "is": "Icelandic",
    "id": "Indonesian",
    "it": "Italian",
    "ja": "Japanese",
    "kn": "Kannada",
    "kk": "Kazakh",
    "ko": "Korean",
    "lv": "Latvian",
    "lt": "Lithuanian",
    "mk": "Macedonian",
    "ms": "Malay",
    "mr": "Marathi",
    "mi": "Maori",
    "ne": "Nepali",
    "no": "Norwegian",
    "fa": "Persian",
    "pl": "Polish",
    "pt": "Portuguese",
    "ro": "Romanian",
    "ru": "Russian",
    "sr": "Serbian",
    "sk": "Slovak",
    "sl": "Slovenian",
    "es": "Spanish",
    "sw": "Swahili",
    "sv": "Swedish",
    "tl": "Tagalog",
    "ta": "Tamil",
    "th": "Thai",
    "tr": "Turkish",
    "uk": "Ukrainian",
    "ur": "Urdu",
    "vi": "Vietnamese",
    "cy": "Welsh"
}
