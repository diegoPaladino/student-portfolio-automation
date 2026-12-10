"""Private composition and credential administration; no deployment commands."""
import argparse
import json
from pathlib import Path
from src import core, settings
from src.experience_auth import AccessStore
from src.portfolio_composition import output_root, export_batch, atomic_json


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    export=sub.add_parser('export')
    export.add_argument('--resume')
    export.add_argument('--activate-local',action='store_true')
    export.add_argument('--regenerate-project',type=int,action='append',default=[],choices=range(13),
                        help='Generate a fresh layout only in this export; saved templates remain untouched.')
    issue=sub.add_parser('issue')
    issue.add_argument('--days',type=int,default=184)
    issue.add_argument('--renew',action='store_true')
    codes=sub.add_parser('issue-codes',help='Local six-digit migration; preserves legacy credentials.')
    codes.add_argument('--days',type=int,default=184)
    codes.add_argument('--renew',action='store_true')
    codes.add_argument('--validated-local',action='store_true',required=True,
                       help='Operator confirms synthetic security/browser validation before private issuance.')
    revoke_code=sub.add_parser('revoke-code')
    revoke_code.add_argument('--subject',required=True)
    revoke=sub.add_parser('revoke')
    revoke.add_argument('--subject',required=True)
    qr=sub.add_parser('qr')
    qr.add_argument('--url',default='http://127.0.0.1:8787/')
    args=parser.parse_args()
    if args.command=='export':
        run,state=export_batch(resume=args.resume,activate=args.activate_local,regenerate_projects=args.regenerate_project,
                               progress=lambda i,total,sid:print(f'{i}/{total} processados'))
        print('Lote privado registrado. Consulte private_output/runs; homologacao humana pendente.')
        return 1 if any(i['status']!='complete' for i in state['items'].values()) else 0
    if args.command=='qr':
        from urllib.parse import urlsplit
        import qrcode
        url=urlsplit(args.url)
        if url.scheme not in ('http','https') or not url.netloc or url.username or url.password or url.query or url.fragment or url.path not in ('','/'):
            raise ValueError('Use somente a URL raiz do portal, sem identificadores ou credenciais.')
        destination=output_root()/'portal-qr-development.png'
        destination.parent.mkdir(parents=True,exist_ok=True)
        qrcode.make(args.url).save(destination)
        print('QR unico do portal gerado na pasta privada. URL local e somente de desenvolvimento.')
        return 0
    store=AccessStore(output_root())
    if args.command=='revoke-code':
        store.revoke_code(args.subject)
        print('Numeric access revoked; legacy credentials preserved.')
        return 0
    if args.command=='issue-codes':
        import time,uuid
        mapping=json.loads((settings.DATA/'publication-map.json').read_text(encoding='utf-8'))
        ids={subject:sid for sid,subject in mapping.items()}
        with store.connect() as db:
            subjects=[r[0] for r in db.execute('SELECT subject FROM subjects WHERE active_release IS NOT NULL')]
            existing={r[0] for r in db.execute('SELECT t.subject FROM access_codes c JOIN tokens t ON t.verifier=c.token_verifier WHERE c.revoked=0 AND c.expires>? AND t.revoked=0 AND t.expires>?',(int(time.time()),)*2)}
        destination=output_root()/('access-code-delivery-'+uuid.uuid4().hex+'.json')
        records={}
        for subject in subjects:
            if subject in existing and not args.renew:continue
            code=store.issue_code(subject,args.days,renew=args.renew)
            records[subject]=dict(local_student_id=ids[subject],code=code)
            # Persist each delivered code immediately, not only at batch completion.
            atomic_json(destination,records)
        print(f'{len(records)} numeric codes saved privately; no credentials printed. Existing codes are skipped unless explicitly renewed.')
        return 0
    if args.command=='revoke':
        store.revoke_subject(args.subject)
        print('Acessos revogados.')
    else:
        import time
        with store.connect() as db:
            subjects=[r['subject'] for r in db.execute('SELECT subject FROM subjects WHERE active_release IS NOT NULL')]
            if not args.renew:
                existing={r['subject'] for r in db.execute('SELECT DISTINCT subject FROM tokens WHERE revoked=0 AND expires>?',(int(time.time()),))}
                subjects=[subject for subject in subjects if subject not in existing]
        # Refuse to overwrite an earlier delivery file. Credentials are never printed.
        import uuid
        delivery=output_root()/('credential-delivery-'+uuid.uuid4().hex+'.json')
        mapping=json.loads((settings.DATA/'publication-map.json').read_text(encoding='utf-8'))
        ids={subject:sid for sid,subject in mapping.items()}
        credentials={subject:dict(local_student_id=ids[subject],token=(store.renew if args.renew else store.issue)(subject,args.days)) for subject in subjects}
        atomic_json(delivery,credentials)
        print(f'{len(credentials)} credenciais gravadas em arquivo privado de entrega; nunca envie esse arquivo ao Git.')
    return 0


if __name__=='__main__': raise SystemExit(main())
