"""Export drafts for human claim review without assigning correctness."""
import argparse
import hashlib
import json
from pathlib import Path


def worksheet(record, source):
    result = record.get('result', record)
    analysis = result.get('analysis', result)
    report = analysis.get('report', '')
    # Paragraphs are review units, not automatically verified atomic claims.
    units = [p.strip() for p in report.split('\n\n') if p.strip()]
    return {'source': str(source), 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'stage': record.get('stage'),
            'complete_response': analysis.get('complete_response', analysis.get('usage',{}).get('finish_reason') == 'stop'),
            'instructions': 'Split compound claims before judging. Check each claim against the raw finding and cited KB section. Candidate sources are not verified citations. Null fields require human review.',
            'findings': analysis.get('findings', [x['finding'] for x in analysis.get('retrieved',[])]),
            'retrieved': analysis.get('retrieved',[]),
            'rows': [{'id':i, 'draft_passage':p, 'claim':None, 'citation':None,
                      'supported':None, 'gap':None, 'reviewer':None, 'notes':None}
                     for i,p in enumerate(units,1)]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    data=worksheet(json.loads(args.source.read_text()),args.source)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    # Never overwrite a human's saved judgments.
    with args.output.open('x') as stream:
        json.dump(data,stream,indent=2)
        stream.write('\n')


if __name__=='__main__':
    main()
