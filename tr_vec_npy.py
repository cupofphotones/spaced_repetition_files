import string
import spacy
import numpy as np
import pandas as pd
from tqdm import tqdm

nlp = spacy.load("en_core_web_trf")

def vec_to_npy(nlp, translations, out_folder):
    #saving vectors to numpy files
    all_words = list() #TODO make it work with sentences afterwards
    for tr in translations:
        check_lst = tr.split(' ')
        if len(check_lst) == 1:
            all_words.append(tr.translate(str.maketrans('', '', string.punctuation)).lower())
    
    all_u_words = list(set(all_words))

    for word_idx in tqdm(range(len(all_u_words))):
        word = all_u_words[word_idx]
        tensor = nlp(word)
        token = tensor._.trf_data.to_dict()['all_outputs'][0][0][0]
        with open(out_folder+'\\'+word+'.npy', 'wb+') as f:
            np.save(f, token)
        f.close()

if __name__ == '__main__':
    df = pd.read_csv('/test_words.csv', encoding='utf8')
    print(df.sample())