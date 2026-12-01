from pathlib import Path
import csv,json,statistics
ROOT=Path(__file__).resolve().parents[1]
def analyze():
    with (ROOT/'data/processed/characters_clean.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    dead=[r for r in rows if r['is_dead'].lower()=='true']
    years=[float(r['death_year']) for r in dead if r['death_year']]
    return {'characters':len(rows),'deaths':len(dead),'no_death_record':len(rows)-len(dead),'missing_death_year':len(dead)-len(years),'mean_death_year':statistics.mean(years)}
if __name__=='__main__':
    result=analyze();(ROOT/'results/recomputed_summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
