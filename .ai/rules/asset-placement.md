# Quy tac dat file va ngoai le thu muc goc

## Vi tri file
- `.md`: theo `.ai/rules/docs-placement.md`; cac file cau hinh AI trong danh sach ngoai le duoc phep o goc.
- `.html` dung lam so do/bao cao cho nguoi xem: dat trong thu muc con phu hop cua `docs/` (mac dinh `docs/06-design/`; bao cao van hanh vao `docs/04-van-hanh/`).
- Anh, logo, video dung lau dai: `assets/`, co the chia thu muc theo loai/nguon ben trong.
- `.json`, `.csv`, `.xml` la du lieu: `data/<nguon>/`; khong dat du lieu runtime vao goc.
- Script tien ich chay mot lan: `scripts/`.
- File tai ve va file tam: `downloads/` hoac `tmp/`; khong commit file tam neu khong co ly do ro rang.
- San pham build, `dist/`, `coverage/` va log: `build/` (vi du `build/dist/`, `build/coverage/`, `build/logs/`).
- Ma nguon va test nam trong cac thu muc ma nguon hien co; khong tu tao thu muc cap goc moi neu chua co quy uoc.

## Ngoai le bat buoc tai goc
Khong di chuyen cac muc sau:

### Cau hinh AI
- Thu muc: `.ai/`, `.claude/`, `.agents/`, `.agent/`, `.codex/`, `.cursor/`.
- File: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.mcp.json`.

### Cau hinh du an va build
- `package.json` va lockfile cua package manager: `package-lock.json`, `npm-shrinkwrap.json`, `pnpm-lock.yaml`, `yarn.lock`, `bun.lock`, `bun.lockb`.
- `go.mod`, `pyproject.toml`, `tsconfig.json`.
- Cac file cau hinh Vite, Next.js, ESLint o goc: `vite.config.*`, `next.config.*`, `eslint.config.*`, `.eslintrc*`.
- `index.html` neu la entry SPA/Vite.
- `Dockerfile`, cac file `docker-compose*`, `compose.yaml`, `compose.yml`, `Makefile`.
- Thu muc `.github/`.
- Cac file `.env*`, `.gitignore`, `LICENSE*`, `README.md`.

## Git ignore
Them `tmp/`, `downloads/`, `dist/` vao `.gitignore` ma khong xoa/sua cac quy tac da co. Neu `.gitignore` chua ton tai, tao moi chi voi cac dong nay va tieu de giai thich.

## Khi khong chac
Neu chua ro vi tri cua file moi, hoi nguoi dung dung mot cau hoi lam ro. Neu van chua xac dinh duoc, dat tam tai `docs/99-ghi-chu/` (tai lieu) hoac `tmp/` (file tam). Khong tu tao them thu muc cap goc.
