from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
def validate():
 with (ROOT/'data/processed/characters_clean.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 assert len({r['character_id'] for r in rows})==len(rows),'Duplicate ID'
 assert len({r['name'] for r in rows})==len(rows),'Duplicate name'
 assert all(r['name'] and r['house'] for r in rows),'Missing required value'
 assert all(not r['book_of_death'] or 1<=int(r['book_of_death'])<=5 for r in rows),'Invalid book'
 assert all(r['is_dead'].lower()=='true' or not r['death_year'] for r in rows),'Inconsistent status'
 return {'rows':len(rows),'valid':True}
if __name__=='__main__':print(json.dumps(validate()))
