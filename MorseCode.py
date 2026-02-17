from itertools import groupby

# Morse Code Table
MORSE_CODE = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
    '--..': 'Z',

    '-----': '0', '.----': '1', '..---': '2', '...--': '3',
    '....-': '4', '.....': '5', '-....': '6', '--...': '7',
    '---..': '8', '----.': '9',
 
    '.-.-.-': '.', '--..--': ',', '..--..': '?', '.----.': "'",
    '-.-.--': '!', '-..-.': '/', '-.--.': '(', '-.--.-': ')',
    '.-...': '&', '---...': ':', '-.-.-.': ';', '-...-': '=',
    '.-.-.': '+', '-....-': '-', '..--.-': '_', '.-..-.': '"',
    '...-..-': '$', '.--.-.': '@'
} 

#  decode_bits 
def decode_bits(bits: str) -> str:
    bits = bits.strip('0')
    if not bits:
        return ""

    runs = [(char, len(list(group))) for char, group in groupby(bits)]
    time_unit = min(length for _, length in runs)

    morse = []

    for char, length in runs:
        units = length // time_unit

        if char == '1':
            if units == 1:
                morse.append('.')
            elif units == 3:
                morse.append('-')
            else:
                morse.append('-' if units > 1 else '.')
        else:
            if units == 3:
                morse.append(' ')
            elif units == 7:
                morse.append('   ')

    return ''.join(morse)

#  decode_morse 
def decode_morse(morse_code: str) -> str:
    return ' '.join(
        ''.join(MORSE_CODE[c] for c in word.split())
        for word in morse_code.strip().split('   ')
    )

#  Example 
if __name__ == "__main__":
    bits = (
        "11001100110011000000110000001111110011001111110011111100000000000000"
        "11001111110011111100111111000000110011001111110000001111110011001100"
        "000011"
    )

    morse = decode_bits(bits)
    text = decode_morse(morse)

    print("Morse Code:", morse)
    print("Decoded Text:", text)
