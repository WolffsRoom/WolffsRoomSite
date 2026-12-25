"""Exporta o catálogo para o app Wolff's Store (PS Vita): _site/store.json e imagens em _site/store/.

Chamado por tools/build.py. Os textos saem só com caracteres Latin-1 (a fonte do app é Latin-1),
capas em 512x288 e capturas em 480x270 (PNG se pixelado, JPG nos outros), com o hash no nome
do arquivo para o app saber quando baixar de novo.

Downloads de cada post (campo `downloads:` no post.md) são resolvidos aqui:
  - `url:` link direto (versão em `versao:`), ou
  - `repo:` + `arquivo:` asset da última release do repo (ou da `tag:`), versão = tag.
A versão do próprio app vem das releases de WolffsRoom/WolffsStore com tag `v*`.
"""
import fnmatch
import hashlib
import io
import json
import os
import re
import unicodedata
import urllib.request

from PIL import Image

APP_REPO = 'WolffsRoom/WolffsStore'
APP_TAG_PREFIX = 'v'
APP_ASSET = 'WolffsStore.vpk'
COVER = (512, 288)
SHOT = (480, 270)
SITE_URL = 'https://wolffsroom.store/'
DEFAULT_ASSET = {'vpk': '*.vpk', 'traducao': '*.zip', 'plugin': '*.*', 'arquivo': '*.*', 'dados': '*.zip', 'app_arquivos': '*.rar'}
DEFAULT_NAME = {'vpk': 'download.vpk', 'traducao': 'traducao.zip', 'plugin': 'plugin.suprx', 'arquivo': 'download.bin', 'dados': 'dados.zip', 'app_arquivos': 'app-patch.rar'}

_DRIVE = re.compile(r'https?://drive\.google\.com/(?:file/d/([\w-]{20,})|(?:open|uc)\?(?:[^#]*&)?id=([\w-]{20,}))')


def drive_direct(url):
    """Link de arquivo do Google Drive -> link que baixa direto (sem abrir a página do Drive)."""
    m = _DRIVE.match(url or '')
    if not m:
        return url
    return f'https://drive.usercontent.google.com/download?id={m.group(1) or m.group(2)}&export=download&confirm=t'

LATIN = {'—': '-', '–': '-', '“': '"', '”': '"', '‘': "'", '’': "'", '…': '...', '→': '>', '←': '<',
         '•': '·', '×': 'x', ' ': ' ', '™': '(TM)', '®': '(R)'}


def latin(s):
    s = str(s or '')
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'\1', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    # Native Vita text uses Latin-1 rather than Markdown styling.
    s = s.replace('**', '').replace('*', '')
    out = []
    for ch in s:
        ch = LATIN.get(ch, ch)
        try:
            ch.encode('latin-1')
            out.append(ch)
        except UnicodeEncodeError:  # ō -> o, ł -> l...: tira o acento que não existe em Latin-1
            base = unicodedata.normalize('NFKD', ch).encode('latin-1', 'ignore').decode('latin-1')
            out.append(base or '?')
    return ''.join(out).replace('\t', ' ').replace('\n', ' ').strip()


# ------------------------------------------------------------------ GitHub releases

_cache = {}


def _api(path):
    if path in _cache:
        return _cache[path]
    req = urllib.request.Request('https://api.github.com' + path, headers={
        'Accept': 'application/vnd.github+json', 'User-Agent': 'WolffsRoomSite-build'})
    tok = os.environ.get('GITHUB_TOKEN')
    if tok:
        req.add_header('Authorization', 'Bearer ' + tok)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
    except Exception as e:  # sem rede, repo privado, limite da API...
        print(f'aviso: GitHub {path}: {e}')
        data = None
    _cache[path] = data
    return data


def _pick_asset(release, pattern):
    for a in (release or {}).get('assets') or []:
        if fnmatch.fnmatch(a['name'].lower(), pattern.lower()):
            return a
    return None


def _version_from_tag(tag, prefix=''):
    t = tag[len(prefix):] if prefix and tag.startswith(prefix) else tag
    return t[1:] if t[:1] in 'vV' and t[1:2].isdigit() else t


def resolve_download(d, post_links):
    """Devolve o download pronto para o app, ou None (com aviso) se não deu para resolver."""
    tipo = d['tipo']
    out = {'tipo': tipo, 'nome': latin(d.get('nome') or ''), 'precisa_dados': bool(d.get('precisa_dados')),
           'titleids': d.get('titleids') or [], 'plugin': latin(d.get('plugin') or ''),
           'aviso_plugin': latin(d.get('aviso_plugin') or ''),
           'instalar': bool(d.get('instalar'))}
    if d.get('url'):
        out['url'] = drive_direct(d['url'])
        out['alternativas'] = [drive_direct(u) for u in d.get('alternativas') or []]
        out['senha'] = d.get('senha') or ''
        out['versao'] = latin(d.get('versao') or '')
        out['tamanho'] = int(d.get('tamanho') or 0)
        out['arquivo'] = d.get('arquivo') or ('' if out['url'] != d['url'] else os.path.basename(d['url'].split('?')[0])) or DEFAULT_NAME[tipo]
    else:
        repo = d['repo']
        rel = _api(f'/repos/{repo}/releases/tags/{d["tag"]}') if d.get('tag') else _api(f'/repos/{repo}/releases/latest')
        asset = _pick_asset(rel, d.get('arquivo') or DEFAULT_ASSET[tipo])
        if not asset:
            print(f'aviso: download sem arquivo na release de {repo} ({d.get("arquivo") or DEFAULT_ASSET[tipo]})')
            return None
        out['url'] = asset['browser_download_url']
        out['versao'] = latin(d.get('versao') or _version_from_tag(rel.get('tag_name') or ''))
        out['tamanho'] = int(asset.get('size') or 0)
        out['arquivo'] = asset['name']
    if not out['nome']:
        out['nome'] = out['arquivo']
    gh = next((u for _, u in post_links if 'github.com' in u), '')
    out['instrucoes'] = d.get('instrucoes') or gh
    return out


def app_release():
    rels = _api(f'/repos/{APP_REPO}/releases?per_page=30') or []
    # GitHub can return releases out of semantic-version order when tags are
    # created/published close together. Always announce the highest v* tag.
    def order(release):
        tag = str(release.get('tag_name', ''))
        version = _version_from_tag(tag, APP_TAG_PREFIX)
        parts = [int(n) for n in re.findall(r'\d+', version)[:4]]
        return tuple((parts + [0, 0, 0, 0])[:4])
    for r in sorted(rels, key=order, reverse=True):
        if r.get('draft') or not str(r.get('tag_name', '')).startswith(APP_TAG_PREFIX):
            continue
        a = _pick_asset(r, APP_ASSET)
        if a:
            version = _version_from_tag(r['tag_name'], APP_TAG_PREFIX)
            # Compatibilidade com a v0.41: ela compara componentes literalmente,
            # então 0.5 precisa ser anunciado como 0.50 no store.json. A v0.5
            # normaliza as duas formas como equivalentes.
            if re.fullmatch(r'\d+\.\d', version):
                version += '0'
            return {'versao': version, 'url': a['browser_download_url'],
                    'tamanho': int(a.get('size') or 0), 'notas': latin((r.get('body') or '')[:400])}
    return None


# ------------------------------------------------------------------ cumulative GitHub release downloads

_GITHUB_REPO_URL = re.compile(
    r'https?://(?:www\.)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:[/#?]|$)',
    re.IGNORECASE)


def github_project_repo(p):
    """Only count a repository tied to the project's release/download links.

    Do not count unrelated GitHub references from sources/credits.
    Explicit release downloads take priority over generic links.
    """
    candidates = []
    for d in p.get('downloads') or []:
        if d.get('repo'):
            candidates.append(d['repo'])
        for url in [d.get('url'), *(d.get('alternativas') or [])]:
            match = _GITHUB_REPO_URL.match(url or '')
            if match and '/releases' in (url or ''):
                candidates.append('/'.join(match.groups()))
    for _, url in p.get('links') or []:
        match = _GITHUB_REPO_URL.match(url or '')
        if match:
            candidates.append('/'.join(match.groups()))
    for repo in candidates:
        if repo and re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
            return repo
    return None


def github_total_downloads(repo):
    """Sum asset.download_count across all published releases, not just latest.

    None signals an unavailable/incomplete count: never misreport it as zero.
    """
    if not repo:
        return None
    total = 0
    for page in range(1, 51):
        releases = _api(f'/repos/{repo}/releases?per_page=100&page={page}')
        if not isinstance(releases, list):
            return None
        for release in releases:
            if release.get('draft'):
                continue
            for asset in release.get('assets') or []:
                count = asset.get('download_count')
                if not isinstance(count, int) or count < 0:
                    return None
                total += count
        if len(releases) < 100:
            return total
    return None  # too many pages: fail closed instead of reporting partial sums


# Public API of the project's self-hosted Gitea/Forgejo instance.
# Explicit allowlist: never send GITHUB_TOKEN or other credentials to this host.
_UPSTREAM_REPO = re.compile(r'https://git\.confessoque\.com/([A-Za-z0-9_-]+)/([A-Za-z0-9_.-]+)/?\Z')

def upstream_release_data(url):
    match = _UPSTREAM_REPO.fullmatch(url or '')
    if not match:
        return None
    root = url.rstrip('/')
    api = 'https://git.confessoque.com/api/v1/repos/' + '/'.join(match.groups())
    releases = []
    try:
        for page in range(1, 51):
            req = urllib.request.Request(
                f'{api}/releases?limit=50&page={page}',
                headers={'Accept': 'application/json', 'User-Agent': 'WolffsRoomSite-build'})
            with urllib.request.urlopen(req, timeout=10) as response:
                # Limit response size; the API is public and receives no secrets.
                raw = response.read(4 * 1024 * 1024 + 1)
                if len(raw) > 4 * 1024 * 1024:
                    return None
                batch = json.loads(raw)
            if not isinstance(batch, list) or any(not isinstance(r, dict) for r in batch):
                return None
            releases.extend(r for r in batch if not r.get('draft'))
            if len(batch) < 50:
                break
        else:
            return None
    except Exception as exc:
        print(f'aviso: releases originais indisponíveis ({match.group(1)}/{match.group(2)}): {type(exc).__name__}')
        return None
    latest = max(releases, key=lambda r: str(r.get('published_at') or r.get('created_at') or ''), default={})
    assets = [a for r in releases for a in (r.get('assets') or [])]
    counts = [a.get('download_count') if isinstance(a, dict) else None for a in assets]
    total = sum(counts) if counts and all(type(c) is int and c >= 0 for c in counts) else None
    # An empty release list has no measured asset-download total.
    return {'repository': root, 'releases_url': root + '/releases',
            'release_count': len(releases), 'latest_tag': str(latest.get('tag_name') or ''),
            'latest_name': str(latest.get('name') or ''),
            'published_at': str(latest.get('published_at') or ''),
            'prerelease': bool(latest.get('prerelease')), 'downloads_total': total}


RE4_LEGACY_RELEASE = '/repos/WolffsRoom/WolffsRoomSite/releases/tags/resident-evil-4-livearea-v1.0.2'
RE4_LEGACY_ASSET = 'ResidentEvil4-v1.0.2-LiveAreaWolff.vpk'
RE4_R2_STATS = 'https://downloads.wolffsroom.store/v1/stats/re4-vpk'


def re4_legacy_count():
    # Count only the former RE4 VPK, never other projects in WolffsRoomSite.
    release = _api(RE4_LEGACY_RELEASE)
    if not isinstance(release, dict) or release.get('draft'):
        return None
    assets = [a for a in release.get('assets') or [] if isinstance(a, dict) and a.get('name') == RE4_LEGACY_ASSET]
    if len(assets) != 1:
        return None
    n = assets[0].get('download_count')
    return n if type(n) is int and n >= 0 else None


def re4_r2_count():
    try:
        req = urllib.request.Request(RE4_R2_STATS, headers={'Accept': 'application/json', 'User-Agent': 'WolffsRoomSite-build'})
        with urllib.request.urlopen(req, timeout=10) as response:
            raw = response.read(2049)
        if len(raw) > 2048:
            return None
        obj = json.loads(raw)
        n = obj.get('downloads') if isinstance(obj, dict) else None
        return n if type(n) is int and n >= 0 else None
    except Exception as exc:
        print(f'aviso: contador R2 de RE4 indisponível ({type(exc).__name__})')
        return None


def populate_download_totals(posts):
    """Cache per repository for one build; share the same totals site/Vita."""
    counts = {}
    for post in posts.values():
        if post.get('download_counter') == 're4-vpk':
            legacy, current = re4_legacy_count(), re4_r2_count()
            post['re4_legacy_downloads'] = legacy
            post['re4_r2_downloads'] = current
            post['github_downloads_total'] = legacy + current if legacy is not None and current is not None else None
            if post.get('upstream_repo'):
                post['upstream_release'] = upstream_release_data(post['upstream_repo'])
            continue
        if post.get('upstream_repo'):
            url = post['upstream_repo']
            if url not in counts:
                counts[url] = upstream_release_data(url)
            info = counts[url]
            post['upstream_release'] = info
            # Existing Vita clients already consume this numeric field. Use the
            # explicitly configured original repo rather than the site's assets.
            post['github_downloads_total'] = info.get('downloads_total') if info else None
            continue
        repo = github_project_repo(post)
        if not repo:
            post['github_downloads_total'] = None
            continue
        if repo.lower() not in counts:
            counts[repo.lower()] = github_total_downloads(repo)
        post['github_downloads_total'] = counts[repo.lower()]


# ------------------------------------------------------------------ imagens

def _fit(img, size, style, pixel):
    W, H = size
    rs = Image.NEAREST if pixel else Image.LANCZOS
    img = img.convert('RGBA')
    bg = Image.new('RGBA', size, (0, 0, 0, 255))
    if style in ('logo', 'conter'):
        k = min(W / img.width, H / img.height) * (0.8 if style == 'logo' else 1)
        im = img.resize((max(1, round(img.width * k)), max(1, round(img.height * k))), rs)
        bg.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2))
        return bg
    k = max(W / img.width, H / img.height)
    im = img.resize((max(W, round(img.width * k)), max(H, round(img.height * k))), rs)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    bg.alpha_composite(im.crop((x, y, x + W, y + H)))
    return bg


def _save(img, pixel, folder, base, out_dir):
    buf = io.BytesIO()
    if pixel:
        rgb = img.convert('RGB')
        colors = rgb.getcolors(256)
        (rgb.quantize(colors=len(colors)) if colors else rgb).save(buf, 'PNG', optimize=True)
        ext = 'png'
    else:
        img.convert('RGB').save(buf, 'JPEG', quality=85, optimize=True)
        ext = 'jpg'
    data = buf.getvalue()
    name = f'{base}-{hashlib.sha1(data).hexdigest()[:8]}.{ext}'
    os.makedirs(os.path.join(out_dir, folder), exist_ok=True)
    with open(os.path.join(out_dir, folder, name), 'wb') as f:
        f.write(data)
    return f'{folder}/{name}'


# ------------------------------------------------------------------ export

def write_modern_catalog(catalog, out_dir):
    """WebP only for clients with a decoder; never change legacy catalogs.

    Keep PNG/JPEG whenever it is smaller. Hash names preserve immutable cache
    behavior and identical URLs are transcoded only once per build.
    """
    import copy
    modern = copy.deepcopy(catalog)
    converted = {}
    for post in modern['posts']:
        def image(rel):
            if not rel:
                return rel
            if rel in converted:
                return converted[rel]
            source = os.path.join(out_dir, rel)
            with Image.open(source) as original:
                buf = io.BytesIO()
                original.convert('RGBA').save(buf, 'WEBP', lossless=bool(post.get('pixel')),
                                              quality=88, method=6)
            data = buf.getvalue()
            result = rel
            if len(data) < os.path.getsize(source):
                name = 'image-' + hashlib.sha1(data).hexdigest()[:12] + '.webp'
                result = os.path.dirname(rel) + '/' + name
                with open(os.path.join(out_dir, result), 'wb') as f:
                    f.write(data)
            converted[rel] = result
            return result
        for key in ('capa', 'icone_download'):
            if post.get(key):
                post[key] = image(post[key])
        post['capturas'] = [image(rel) for rel in post.get('capturas', [])]
    with open(os.path.join(out_dir, 'store-v134.json'), 'w', encoding='utf-8') as f:
        json.dump(modern, f, ensure_ascii=False, separators=(',', ':'))


def _texts(src):
    blocks = []
    for s in src.get('secs') or []:
        blocks.append(['sec', latin(s['title'])])
        blocks += [['para', latin(x)] for x in s['paras']]
        blocks += [['item', latin(x)] for x in s['items']]
    return {
        'titulo': latin(src.get('title')), 'tag': latin(src.get('tag')), 'status': latin(src.get('status')),
        'resumo': latin(src.get('desc')), 'chamada': latin(src.get('feature_text')),
        'titulo_barras': latin(src.get('bars_title')), 'sobre': latin(src.get('about')), 'blocos': blocks,
        'barras': [[latin(a), int(b), latin(c or '')] for a, b, c in src.get('bars') or []],
        'ficha': [[latin(k), latin(v)] for k, v in src.get('meta') or []],
        'links': [[latin(k), drive_direct(v)] for k, v in src.get('links') or []],
        'fontes': [[latin(k), v] for k, v in src.get('sources') or []],
        'clock': [[latin(k), latin(v)] for k, v in src.get('clock') or []],
    }


def write_store(posts, order, feat, groups, out_dir):
    store_dir = 'store'
    items = []
    for slug in order:
        p = posts[slug]
        en = {**p, **(p['en'] or {})}
        it = {
            'slug': slug, 'cat': p['cat'], 'subcategoria': p.get('subcat') or '', 'grupo': groups.index(p['group']), 'data': p['date'].isoformat(),
            'atualizado_em': p['updated'].isoformat() if p.get('updated') else '',
            'destaque': slug == feat, 'pixel': p['pixel'],
            'progresso': p['progress'] if p['progress'] is not None else -1,
            'pt': _texts(p), 'en': _texts(en), 'capturas': [],
            'video': f'https://youtu.be/{p["video"]}' if p['video'] else '',
            'video_arquivo': drive_direct(p['video_file']) if str(p.get('video_file') or '').startswith('http')
                             else (SITE_URL + p['video_file'] if p.get('video_file') else ''),
            'trofeus': bool(p.get('trophies')),
            'autor': latin(p.get('author') or ''),
            'autor_url': p.get('author_url') or '',
            'novidade': p.get('news_kind') or '',
            'github_downloads_total': p.get('github_downloads_total'),
            'upstream_release': p.get('upstream_release'),
            'notificacao_titleid': p.get('notification_titleid') if re.fullmatch(r'[A-Z0-9]{9}',p.get('notification_titleid') or '') else '',
            'enquete': ({**p['poll'],
                         'closed': bool(p['poll'].get('counts')),
                         'counts': p['poll'].get('counts') or [],
                         'question_pt': p['poll']['question'],
                         'options_pt': p['poll']['options'],
                         'question_en': (p.get('en') or {}).get('poll_question', p['poll']['question']),
                         'options_en': (p.get('en') or {}).get('poll_options', p['poll']['options'])}
                        if p.get('poll') else None),
            'downloads': [],
        }
        if p['cover']:
            img = Image.open(os.path.join(p['folder'], os.path.basename(p['cover'])))
            it['capa'] = _save(_fit(img, COVER, p['cover_style'], p['pixel']), p['pixel'], f'{store_dir}/{slug}', 'capa', out_dir)
        if p.get('download_icon'):
            icon_path = os.path.join(p['folder'], os.path.basename(p['download_icon']))
            img = Image.open(icon_path).convert('RGBA')
            img.thumbnail((128, 128), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            img.save(buf, 'PNG', optimize=True)
            data = buf.getvalue()
            folder = f'{store_dir}/{slug}'
            filename = f'icon-{hashlib.sha1(data).hexdigest()[:8]}.png'
            os.makedirs(os.path.join(out_dir, folder), exist_ok=True)
            with open(os.path.join(out_dir, folder, filename), 'wb') as f:
                f.write(data)
            it['icone_download'] = f'{folder}/{filename}'
        for i, s in enumerate(p['shots']):
            img = Image.open(os.path.join(p['folder'], os.path.basename(s)))
            it['capturas'].append(_save(_fit(img, SHOT, 'conter', p['pixel']), p['pixel'], f'{store_dir}/{slug}', f'cap{i}', out_dir))
        for d in p.get('downloads') or []:
            # Legacy clients (v0.99.x) use store.json and must never receive
            # ZIP-with-VPK, AES rePatch or RAR installs meant for v1.0.
            if d.get('app_pendente') or d.get('app_min'):
                continue
            r = resolve_download(d, p['links'] + p.get('sources', []))
            if r:
                it['downloads'].append(r)
        items.append(it)
    release = app_release()
    store = {'formato': 1, 'app': release, 'posts': items,
             'enquetes_api': os.environ.get('WOLFFS_POLL_API_URL', '').rstrip('/')}
    poll_config = {'formato': 1, 'polls': [posts[slug]['poll'] for slug in order
                   if posts[slug].get('poll')]}
    for item in poll_config['polls']:
        item.pop('counts', None)  # vote totals are a separate, post-close result
    with open(os.path.join(out_dir, 'polls.json'), 'w', encoding='utf-8') as f:
        json.dump(poll_config, f, ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(out_dir, 'store.json'), 'w', encoding='utf-8') as f:
        json.dump(store, f, ensure_ascii=False, separators=(',', ':'))

    # v1.0 reads its own catalog. Old installed versions remain on store.json,
    # avoiding accidental unsafe interpretation of the new package types.
    import copy
    v1 = copy.deepcopy(store)
    by_slug = {item['slug']: item for item in v1['posts']}
    for slug in order:
        p = posts[slug]
        for d in p.get('downloads') or []:
            if d.get('app_pendente') or d.get('app_min') != '1.0':
                continue
            resolved = resolve_download(d, p['links'] + p.get('sources', []))
            if resolved:
                by_slug[slug]['downloads'].append(resolved)
    with open(os.path.join(out_dir, 'store-v1.json'), 'w', encoding='utf-8') as f:
        json.dump(v1, f, ensure_ascii=False, separators=(',', ':'))

    # v1.0.3+ reads its own catalog: earlier clients do not know the optional
    # CapUnlocker pre-install warning yet.
    v103 = copy.deepcopy(v1)
    by_slug_v103 = {item['slug']: item for item in v103['posts']}
    for slug in order:
        for d in posts[slug].get('downloads') or []:
            if d.get('app_pendente') or d.get('app_min') != '1.0.3':
                continue
            resolved = resolve_download(d, posts[slug]['links'] + posts[slug].get('sources', []))
            if resolved:
                by_slug_v103[slug]['downloads'].append(resolved)
    with open(os.path.join(out_dir, 'store-v103.json'), 'w', encoding='utf-8') as f:
        json.dump(v103, f, ensure_ascii=False, separators=(',', ':'))

    # Store v1.0.5+ has explicit, confirmed taiHEN plugin installation.
    # Older clients still receive their own catalog without install-only rows.
    v105 = copy.deepcopy(v103)
    by_slug_v105 = {item['slug']: item for item in v105['posts']}
    for slug in order:
        for d in posts[slug].get('downloads') or []:
            if d.get('app_pendente') or d.get('app_min') not in ('1.0.4', '1.0.5'):
                continue
            resolved = resolve_download(d, posts[slug]['links'] + posts[slug].get('sources', []))
            if resolved:
                by_slug_v105[slug]['downloads'].append(resolved)
    with open(os.path.join(out_dir, 'store-v105.json'), 'w', encoding='utf-8') as f:
        json.dump(v105, f, ensure_ascii=False, separators=(',', ':'))

    # The released Vita client recognizes RE4's special texture installer by
    # the original internal slug. Preserve that ID only in store-v115.json:
    # the website and older catalogs retain the new public slug.
    v115 = copy.deepcopy(v105)
    slug = 'resident-evil-4-gamecube'
    re4 = next((it for it in v115['posts'] if it['slug'] == slug), None)
    if re4:
        with open(os.path.join(os.path.dirname(__file__), 're4-textures.json'), encoding='utf-8') as f:
            manifest = json.load(f)
        textures = manifest['textures']
        expected = ['Textures-0-None.zip', 'Textures-1-Basic.zip', 'Textures-2-Medium.zip',
                    'Textures-3-High.zip', 'Textures-4-Complete.zip']
        assert manifest['format'] == 1 and manifest['game'] == 'RE4GC0001'
        assert [p['filename'] for p in textures] == expected
        assert [p['mode'] for p in textures] == ['remove_hd_files'] + ['extract'] * 4
        assert [d['arquivo'] for d in re4['downloads']] == [
            'RE4-v1.1.4.vpk', 'Data-RE4-1.1.4.zip', 'Dublagem-PTBR-RE4-1.1.4.zip']
        data = re4['downloads'][1]
        # The generic Vita libzip opener cannot reliably seek within the
        # 2.7 GB full ZIP. Use the released app's verified six-part installer,
        # preserving its legacy slug dispatch and eight-entry catalog limit.
        with open(os.path.join(os.path.dirname(__file__), 're4-data-v114.json'), 'rb') as f:
            raw = f.read()
        split = json.loads(raw)
        pak, extras = split['data_pak'], split['extras']
        parts, entries = pak['parts'], extras['entries']
        assert split['format'] == 1 and split['game'] == 'RE4GC0001'
        assert pak['path'] == 're4gc/data.pak' and 0 < pak['bytes'] <= 2**32
        assert re.fullmatch(r'[a-f0-9]{64}', pak['sha256'])
        assert len(parts) == 6 and [p['index'] for p in parts] == list(range(1, 7))
        assert sum(p['part_bytes'] for p in parts) == pak['bytes']
        assert 0 < len(entries) < 32
        assert len({e['path'] for e in entries}) == len(entries)
        for i, part in enumerate(parts, 1):
            assert 0 < part['part_bytes'] <= 512 * 1024 * 1024
            assert part['member'] == f're4gc/.wolffs-parts/data.pak.part{i:02}'
            assert re.fullmatch(r'[a-f0-9]{64}', part['part_sha256'])
        for item in parts + [extras]:
            assert 0 < item['bytes'] < 2**31
            assert re.fullmatch(r'[a-f0-9]{64}', item['sha256'])
            assert item['direct_url'] == 'https://downloads.wolffsroom.store/v1/download/re4-v114-data/' + item['filename']
        for entry in entries:
            path = entry['path']
            assert path.startswith('re4gc/') and len(path) < 240
            assert not path.startswith(('re4gc/card/', 're4gc/HD/'))
            assert '..' not in path and ':' not in path and chr(92) not in path
            assert 0 <= entry['bytes'] <= 2**32
        digest = hashlib.sha256(raw).hexdigest()
        filename = 're4-install-v114-' + digest[:16] + '.json'
        with open(os.path.join(out_dir, filename), 'wb') as f:
            f.write(raw)
        re4['downloads'][1] = dict(data,
            nome='Resident Evil 4 - Data v1.1.4 (7 parts)',
            url=SITE_URL + filename, arquivo='re4-install.json',
            tamanho=sum(p['bytes'] for p in parts) + extras['bytes'],
            re4_mode=1, re4_sha256=digest)
        options = []
        for level, pack in enumerate(textures):
            assert type(pack['bytes']) is int and pack['bytes'] > 0
            assert re.fullmatch(r'[a-f0-9]{64}', pack['sha256'])
            assert pack['url'] == 'https://downloads.wolffsroom.store/v1/download/re4-textures/' + pack['filename']
            options.append(dict(data,
                nome=['Textures - None (Original)', 'Textures - Basic', 'Textures - Medium',
                      'Textures - High', 'Textures - Complete'][level],
                url=pack['url'], arquivo=pack['filename'], versao='',
                tamanho=pack['bytes'] if level else 0, re4_mode=2 if level else 3,
                re4_sha256=pack['sha256']))
        re4['downloads'] += options
        assert len(re4['downloads']) == 8  # MAX_DLS in released Vita app
        re4['site_slug'] = slug
        re4['slug'] = 'resident-evil-4-livearea-manual'
    with open(os.path.join(out_dir, 'store-v115.json'), 'w', encoding='utf-8') as f:
        json.dump(v115, f, ensure_ascii=False, separators=(',', ':'))
    write_modern_catalog(v115, out_dir)

    nd = sum(len(i['downloads']) for i in items)
    v1_nd = sum(len(i['downloads']) for i in v1['posts'])
    app = store['app']['versao'] if store['app'] else 'nenhuma'
    print(f'store.json: {len(items)} posts, {nd} downloads (legacy); store-v1.json: {v1_nd} downloads, app {app}')
