"""P004: bounded compositional English/Spanish travel-phrase translator.
Owned grammar and lexicon; unsupported language is rejected, never guessed.
"""
import argparse
import json
import re

OBJECTS = {'water':'agua','help':'ayuda','a ticket':'un billete','food':'comida'}
PLACES = {'station':'estación','library':'biblioteca','hotel':'hotel'}
NAME = r'[A-Z][a-z]{1,30}'

def translate(text, source='en', target='es'):
    if (source,target) not in [('en','es'),('es','en')]:
        raise ValueError('supported pairs: en/es and es/en')
    if not isinstance(text, str) or not text.strip() or len(text)>4000:
        raise ValueError('text must contain 1..4000 characters')
    s=text.strip()
    reverse=source=='es'
    objects={v:k for k,v in OBJECTS.items()} if reverse else OBJECTS
    places={v:k for k,v in PLACES.items()} if reverse else PLACES
    output=None
    pattern=rf'({NAME}) (no )?necesita (.+)\.' if reverse else rf'({NAME}) (needs|does not need) (.+)\.'
    match=re.fullmatch(pattern,s)
    if match and match[3] in objects:
        name,negative,obj=match[1], bool(match[2]) if reverse else match[2]=='does not need', objects[match[3]]
        output=f'{name} '+('does not need ' if negative else 'needs ')+obj+'.' if reverse else f'{name} '+('no ' if negative else '')+'necesita '+obj+'.'
    pattern=r'(No necesito|Necesito) (.+)\.' if reverse else r'I (need|do not need) (.+)\.'
    match=re.fullmatch(pattern,s)
    if match and match[2] in objects:
        negative=match[1]=='No necesito' if reverse else match[1]=='do not need'
        output=('I do not need ' if negative else 'I need ')+objects[match[2]]+'.' if reverse else ('No necesito ' if negative else 'Necesito ')+objects[match[2]]+'.'
    pattern=r'¿Dónde está (?:la|el) (.+)\?' if reverse else r'Where is the (.+)\?'
    match=re.fullmatch(pattern,s)
    if match and match[1] in places and (not reverse or s == f'¿Dónde está {"el" if match[1]=="hotel" else "la"} {match[1]}?'):
        place=places[match[1]]
        output=f'Where is the {place}?' if reverse else f'¿Dónde está {"el" if match[1]=="hotel" else "la"} {place}?'
    return {'status':'translated' if output else 'unsupported','translation':output,'source_language':source,'target_language':target,'algorithm':'owned-finite-grammar','scope':'Travel needs and location questions only; not general machine translation.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('text'); p.add_argument('--source',default='en'); p.add_argument('--target',default='es')
    a=p.parse_args(); print(json.dumps(translate(a.text,a.source,a.target),ensure_ascii=False))
