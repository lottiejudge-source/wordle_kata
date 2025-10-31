import unittest

class WordleTest(unittest.TestCase):
    def test_invalid_length_too_short(self):
        self.assertEqual(wordle('tree', 'cat'), 'Please enter two five letter words')

    def test_invalid_length_too_long(self):
        self.assertEqual(wordle('trees', 'caaaaaat'), 'Please enter two five letter words')
    
    def test_same_words(self):
        self.assertEqual(wordle('trees', 'trees'), "22222" )
    
    def test_diffrent_words(self):
        self.assertEqual(wordle('onion', 'trees'), "00000" )
    
    def test_some_characters_same(self):
        self.assertEqual(wordle('track', 'trees'), "22000" )
    
    def test_characters_in_wrong_position(self):
        self.assertEqual(wordle('trees', 'seert'), "11211")
    
    def test_game_working_as_should(self):
        self.assertEqual(wordle('crate', 'treat'), "02111")
    
    def test_game_working_as_should(self):
        self.assertEqual(wordle('treat', 'crate'), "12110")
    
    def test_input_numbers(self):
        self.assertEqual(wordle(12345, 'crate'), "Please only input letters")
    
    def test_input_string_of_numbers(self):
        self.assertEqual(wordle("12345", 'crate'), "Please only input letters")

    
def wordle(guess, answer):
    if type(guess) is not str or type(answer) is not str :
        return 'Please only input letters'
# can use not operator intead of == operator here, is that more pyhtonic?    
    if not guess.isalpha()  or not answer.isalpha() :
        return "Please only input letters"

    if len(guess) is not 5 or len(answer) is not 5 :
        return 'Please enter two five letter words'

    result = ""
    
    remaining_characters = answer

    for i, char in enumerate(guess) :
        if guess[i] == answer[i] :
           result += "2"
        elif guess[i] in remaining_characters:
           result += "1"
           remaining_characters = remaining_characters.replace(char, "", 1)
           print(char)
        else:    
           result += "0"

     
    
    return result


if __name__ == "__main__":
    unittest.main()  