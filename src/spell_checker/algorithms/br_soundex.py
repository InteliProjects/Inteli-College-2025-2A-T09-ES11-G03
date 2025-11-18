"""Brazilian Portuguese Soundex algorithm."""
from spell_checker.algorithms.base_algorithm import BaseSimilarityAlgorithm


class BRSoundexAlgorithm(BaseSimilarityAlgorithm):
    """
    Brazilian Portuguese phonetic algorithm.

    Based on Soundex but adapted for Portuguese phonetics.
    Handles common Portuguese sounds like 'ç', 'nh', 'lh', 'ch', etc.
    """

    def calculate_similarity(self, word1: str, word2: str) -> float:
        """Calculate phonetic similarity."""
        code1 = self.br_soundex(word1)
        code2 = self.br_soundex(word2)

        # Return 1.0 if phonetic codes match, 0.0 otherwise
        # Could be refined to use partial matching
        return 1.0 if code1 == code2 else 0.0

    @staticmethod
    def br_soundex(word: str) -> str:
        """
        Generate Brazilian Portuguese soundex code.

        Args:
            word: Input word

        Returns:
            Phonetic code
        """
        if not word:
            return ""

        # Convert to uppercase and remove accents
        word = word.upper()

        # Replace Portuguese-specific characters and phonemes
        replacements = [
            ('Ç', 'S'),
            ('Á', 'A'), ('À', 'A'), ('Ã', 'A'), ('Â', 'A'),
            ('É', 'E'), ('È', 'E'), ('Ê', 'E'),
            ('Í', 'I'), ('Ì', 'I'),
            ('Ó', 'O'), ('Ò', 'O'), ('Õ', 'O'), ('Ô', 'O'),
            ('Ú', 'U'), ('Ù', 'U'),
            # Portuguese digraphs (order matters - longer patterns first)
            ('NH', '3'),  # ñ sound
            ('LH', '4'),  # lh sound
            ('CH', '5'),  # sh sound
            ('QU', 'C'),  # que, qui sounds like ke, ki
            ('GU', 'G'),
            ('PH', 'F'),
            ('Y', 'I'),
            ('W', 'V'),
            ('K', 'C'),  # K is rare in Portuguese, treat like C
            ('Q', 'C'),  # Q alone (handles typos like "qeijo")
            # H after consonants
            ('BH', 'B'), ('DH', 'D'), ('GH', 'G'),
        ]

        for old, new in replacements:
            word = word.replace(old, new)

        # Save first letter
        first_letter = word[0] if word else ''

        # Map consonants to codes (Brazilian Portuguese specific)
        # 1: B, F, P, V (labials)
        # 2: C, G, J, K, Q, S, X, Z (sibilants)
        # 3: D, T (dentals)
        # 4: L (lateral)
        # 5: M, N (nasals)
        # 6: R (rhotic)
        # 3, 4, 5 are reserved for NH, LH, CH from above

        consonant_map = {
            'B': '1', 'F': '1', 'P': '1', 'V': '1',
            'C': '2', 'G': '2', 'J': '2', 'S': '2', 'X': '2', 'Z': '2',
            'D': '3', 'T': '3',
            'L': '4',
            'M': '5', 'N': '5',
            'R': '6',
            'K': '2', 'Q': '2',  # Just in case any slip through
        }

        # Build soundex code
        code = first_letter
        previous_code = consonant_map.get(first_letter, '0')

        for char in word[1:]:
            if char in consonant_map:
                current_code = consonant_map[char]
                # Only add if different from previous
                if current_code != previous_code:
                    code += current_code
                    previous_code = current_code
            elif char in '34':  # NH, LH codes
                if char != previous_code:
                    code += char
                    previous_code = char
            else:  # Vowels
                previous_code = '0'

        # Pad or trim to 4 characters
        code = (code + '0000')[:4]

        return code
