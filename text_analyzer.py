import sys
import re
from collections import Counter
from pathlib import Path

def count_specific_word(text:str,word:str)-> int:
    words = re.findall(r"\b[a-zA-Z]+(?:'[a-zA-Z]+)?|b",text.lower())
    target = word.lower()
    return sum(1 for w in words if w == target)

def identify_most_common_word(text:str)->str:
    words= re.findall(r"\b[a-zA-Z]+(?:'[a-zA-Z]+)?\b", text.lower())
    if not words:
        return None
    counter = Counter(words)
    return counter.most_common(1)[0][0]

def  calculate_avarage_word_length(text:str)-> float:
    words = re.findall(r"\b[a-zA-Z]+(?:'[a-zA-Z]+)?\b",text)
    if not words:
        return 0.0
    total_len=0
    for w in words:
        total_len +=len(w)
    return total_len / len(words)

def count_paragraphs(text:str)-> int:
    if not text.strip():
        return 1
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n',text)if p.strip()]
    return len(paragraphs)

def count_sentences(text:str)-> int:
    if not text.strip():
        return 1
