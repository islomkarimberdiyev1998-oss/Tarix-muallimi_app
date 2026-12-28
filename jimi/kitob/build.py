#!/usr/bin/env python3
"""Qo‘shimcha kitoblar (Yangilangan darsliklar, 11-sinf ostida) → kitoblar.json.

python3 jimi/kitob/build.py
Manba: jimi/kitob/<kitob>-<NN>.txt – 1-qator «# mavzu nomi», keyin har qator: savol|to‘g‘ri|xato|xato|xato
Qoida: raqam, foiz, sana va hikoya so‘ralmaydi – faqat joy, shaxs, atama, shartnoma, tashkilot nomlari.
"""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
BOOKS = [('us1', 'Qamariddin Usmonov 1-qism'), ('us2', 'Qamariddin Usmonov 2-qism'), ('lf', 'Mo‘yli Falsafa: Jahon tarixi')]
N = 70


def main():
    books, total, seen = {}, 0, {}
    for key, _ in BOOKS:
        topics = []
        for path in sorted(glob.glob(os.path.join(HERE, key + '-*.txt'))):
            lines = [x.strip() for x in open(path, encoding='utf-8') if x.strip()]
            assert lines[0].startswith('# '), path
            qs = []
            for line in lines[1:]:
                p = [x.strip() for x in line.split('|')]
                assert len(p) == 5 and all(p), (path, line)
                assert not re.search(r'\d|foiz', line), (path, 'raqam', line)
                assert len({x.lower() for x in p[1:]}) == 4, (path, 'variant', line)
                k = re.sub(r'\W', '', p[0].lower())
                assert k not in seen, (path, 'takror', line)
                seen[k] = 1
                qs.append({'q': p[0], 'a': p[1:], 'c': 0, 'e': f'To‘g‘ri javob: {p[1]}.'})
            n = os.path.basename(path)[len(key) + 1:-4]
            topics.append({'id': f'{key}-{n}', 'title': lines[0][2:], 'questions': qs})
            total += len(qs)
            if len(qs) != N:
                print(os.path.basename(path), len(qs), 'ta savol', file=sys.stderr)
        if topics:
            books[key] = {'topics': topics}
    data = {'sections': {'yangi': {'grades': {'11': {'books': books}}}}}
    with open(os.path.join(ROOT, 'kitoblar.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n')
    print({k: len(v['topics']) for k, v in books.items()}, total, 'savol')


if __name__ == '__main__':
    main()
