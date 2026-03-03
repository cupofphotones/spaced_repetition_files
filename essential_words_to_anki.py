import os
import pandas as pd

class EssentialWordsToAnki:

    def __init__(self, words_file, sounds_file, folder):
        self.words_file = words_file
        self.sounds_file = sounds_file
        self.folder = folder

        self.words = pd.read_csv(words_file)

        self.sounds = pd.read_csv(sounds_file)
        self.sounds = self.sounds.set_index('word')

    def _make_files(self):

        for line in self.words.values.tolist():
            if line[0] not in os.listdir(self.folder):
                os.mkdir(os.path.join(self.folder, line[0]))
        for line in self.words.values.tolist():
            with open(os.path.join(self.folder, line[0], line[1]+'.csv'), 'w+') as f:
                pass

    def _fill_files(self):

        for line in self.words.values.tolist():
            word = line[2].strip(' ')
            transcript = self.get_word_transripts(word)
            translation = line[3]
            with open(os.path.join(self.folder, line[0], line[1]+'.csv'), 'a', encoding='utf8') as f:
                f.write('<div>'+word+'<br>'+transcript+'</div>;'+translation+'\n')

    def _get_sound_of_words(self, words):
        sounds = []
        for i, w in enumerate(words):
            if w == 'ո' and i != len(words)-1:
                if words[i+1] == 'ւ':
                    w = 'ու'
            if w == 'ւ':
                continue
            if w in self.sounds.index:
                sounds.append(self.sounds.loc[w].sound)
            else:
                sounds.append(None)
        return sounds

    def _make_transcription(self, ipa_lst):
        transcript = '['
        for ch in ipa_lst:
            if ch is not None:
                ch = ch.strip('//')
                transcript += ch
        return transcript + ']'
    
    def get_word_transripts(self, word):
        ipa_lst = self._get_sound_of_words(word)
        return self._make_transcription(ipa_lst)
    
    def make_files(self):
        self._make_files()
        self._fill_files()

if __name__ == '__main__':

    words_file = 'words_with_essentials.csv'
    sounds_file = 'sound_of_words.csv'
    folder = 'C:\\Users\\lolwh\\Documents\\sosok_surikata\\home_scripts\\hy\\to_anki'

    ewta = EssentialWordsToAnki(words_file, sounds_file, folder)
    ewta.make_files()