#!/usr/bin/env bash
# ==============================================================================
# install.sh — Instalador multi-plataforma de stvn_created_skills
#
# Uso:
#   ./install.sh --interactive           # Wizard interactivo por uso + externos
#   ./install.sh --all                   # Instala las 8 categorías del repo (copia)
#   ./install.sh --pack video            # Paquete completo: design | video | crm | photo | tools | all
#   ./install.sh --category motion-graphics-styles
#   ./install.sh --type video-editing
#   ./install.sh --skill steven-oauth-verifier
#   ./install.sh --link                  # Usa symlinks (útil para git pull)
#   ./install.sh --target ./.agents/skills
#   ./install.sh --list
# ==============================================================================

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${HOME}/.gemini/config/skills"
MODE="copy"
CATEGORY=""
PACK=""
SKILL_NAME=""
LIST_ONLY=0
INTERACTIVE=0

CATEGORIES=(
  "crm-and-saas"
  "cloud-deploy-and-security"
  "ui-ux-and-design"
  "tools"
  "creative-agency-video"
  "video-editing"
  "motion-graphics-styles"
  "affinity-photo"
)

usage() {
  cat <<EOF
Uso: $(basename "$0") [opciones]

Opciones:
  -i, --interactive     Ejecutar el asistente interactivo (elige uso/paquetes + skills externas)
  --all                 Instalar todas las categorías del repo (por defecto si no se pasa opción)
  --pack <nombre>       Instalar un paquete por caso de uso:
                        design | video | crm | photo | tools | all
  --category, --type <nombre>
                        Instalar solo una categoría específica:
                        crm-and-saas | cloud-deploy-and-security | ui-ux-and-design | tools |
                        creative-agency-video | video-editing | motion-graphics-styles | affinity-photo
  --skill <nombre>      Instalar una skill específica por nombre de carpeta
  --target <ruta>       Carpeta destino (por defecto: ~/.gemini/config/skills)
  --link                Crear enlaces simbólicos (symlinks) en vez de copiar
  --list                Listar categorías y skills disponibles sin instalar
  -h, --help            Mostrar esta ayuda
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -i|--interactive) INTERACTIVE=1; shift ;;
    --all) CATEGORY=""; PACK=""; SKILL_NAME=""; shift ;;
    --pack) PACK="${2:-}"; shift 2 ;;
    --category|--type) CATEGORY="${2:-}"; shift 2 ;;
    --skill) SKILL_NAME="${2:-}"; shift 2 ;;
    --target) TARGET_DIR="${2:-}"; shift 2 ;;
    --link) MODE="link"; shift ;;
    --list) LIST_ONLY=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Opción desconocida: $1" >&2; usage; exit 1 ;;
  esac
done

list_skills() {
  for cat in "${CATEGORIES[@]}"; do
    local cat_dir="${REPO_ROOT}/${cat}"
    [[ -d "$cat_dir" ]] || continue
    echo "[$cat]"
    for d in "$cat_dir"/*/; do
      [[ -f "${d}SKILL.md" ]] || continue
      echo "  - $(basename "$d")"
    done
  done
}

if [[ "$LIST_ONLY" -eq 1 ]]; then
  list_skills
  exit 0
fi

install_one_skill() {
  local src_dir="$1"
  local name
  name="$(basename "$src_dir")"
  local dest_dir="${TARGET_DIR}/${name}"

  if [[ "$MODE" == "link" ]]; then
    rm -rf "$dest_dir"
    ln -s "$src_dir" "$dest_dir"
    echo "  [link] $name -> $dest_dir"
  else
    rm -rf "$dest_dir"
    mkdir -p "$dest_dir"
    cp -R "${src_dir}/." "$dest_dir/"
    find "$dest_dir" -name ".DS_Store" -delete 2>/dev/null || true
    echo "  [copy] $name -> $dest_dir"
  fi
}

install_categories() {
  local cats=("$@")
  mkdir -p "$TARGET_DIR"
  echo "Instalando skills en ${TARGET_DIR} (modo: ${MODE})..."
  for cat in "${cats[@]}"; do
    local local_cat="${REPO_ROOT}/${cat}"
    [[ -d "$local_cat" ]] || continue
    echo "==> ${cat}"
    for d in "$local_cat"/*/; do
      [[ -f "${d}SKILL.md" ]] || continue
      install_one_skill "${d%/}"
      COUNT=$((COUNT + 1))
    done
  done
}

ask_yn() {
  local prompt="$1"
  local default_ans="${2:-N}"
  local reply=""
  if [[ "$default_ans" == "Y" ]]; then
    read -r -p "${prompt} [S/n]: " reply
    reply="${reply:-S}"
  else
    read -r -p "${prompt} [s/N]: " reply
    reply="${reply:-N}"
  fi
  [[ "$reply" =~ ^[SsYy]$ ]]
}

run_interactive() {
  echo "======================================================================"
  echo "  stvn_created_skills — Asistente Interactivo de Instalación"
  echo "======================================================================"
  echo ""
  echo "Carpeta destino actual: ${TARGET_DIR}"
  read -r -p "Presiona Enter para mantenerla o escribe otra ruta: " custom_target
  if [[ -n "$custom_target" ]]; then
    TARGET_DIR="${custom_target/#\~/$HOME}"
  fi

  if ask_yn "¿Usar enlaces simbólicos (--link) para actualizar con git pull?" "N"; then
    MODE="link"
  else
    MODE="copy"
  fi

  echo ""
  echo "¿Qué paquetes quieres instalar? (puedes elegir varios separados por coma, ej: 1,2):"
  echo "  1) Diseño UI/UX & Frontend            (ui-ux-and-design: 9 skills)"
  echo "  2) Video, Motion Graphics & Audio     (creative-agency-video + video-editing + motion-graphics-styles: 51 skills)"
  echo "  3) CRM Omnicanal, SaaS & Cloud        (crm-and-saas + cloud-deploy-and-security: 12 skills)"
  echo "  4) Fotografía & Color en Affinity MCP (affinity-photo: 14 skills)"
  echo "  5) Herramientas, Meta-Skills & ADB    (tools: 4 skills)"
  echo "  6) Todo el ecosistema completo        (todas las 8 categorías: 90 skills)"
  echo ""
  read -r -p "Selección [6]: " choices
  choices="${choices:-6}"

  local selected_cats=()
  local want_design=0
  local want_video=0
  local want_all=0

  add_cat() {
    local c="$1"
    local existing
    for existing in "${selected_cats[@]:-}"; do
      [[ "$existing" == "$c" ]] && return 0
    done
    selected_cats+=("$c")
  }

  IFS=',' read -ra PARTS <<< "$choices"
  for part in "${PARTS[@]}"; do
    part="${part// /}"
    case "$part" in
      1) add_cat "ui-ux-and-design"; want_design=1 ;;
      2) add_cat "creative-agency-video"; add_cat "video-editing"; add_cat "motion-graphics-styles"; want_video=1 ;;
      3) add_cat "crm-and-saas"; add_cat "cloud-deploy-and-security" ;;
      4) add_cat "affinity-photo" ;;
      5) add_cat "tools" ;;
      6)
        for c in "${CATEGORIES[@]}"; do add_cat "$c"; done
        want_design=1
        want_video=1
        want_all=1
        ;;
      *) echo "Aviso: opción desconocida '${part}', omitida." ;;
    esac
  done

  if [[ "${#selected_cats[@]}" -eq 0 ]]; then
    echo "No se seleccionó ninguna categoría válida. Saliendo." >&2
    exit 1
  fi

  echo ""
  install_categories "${selected_cats[@]}"

  echo ""
  echo "=== Packs Externos Opcionales ==="
  if [[ "$want_design" -eq 1 ]]; then
    if ask_yn "¿Instalar Taste Skill (Leonxlnx/taste-skill — 13 skills de diseño)?" "N"; then
      npx -y skills add Leonxlnx/taste-skill -y || echo "Aviso: falló instalación de Taste Skill."
    fi
    if ask_yn "¿Instalar Emil Kowalski Animations (emilkowalski/skills — 13 skills)?" "N"; then
      npx -y skills add emilkowalski/skills -y || echo "Aviso: falló instalación de emilkowalski/skills."
    fi
    if ask_yn "¿Instalar Unslop (heydamir/unslop)?" "N"; then
      local tmp_unslop
      tmp_unslop="$(mktemp -d)"
      if git clone --depth 1 https://github.com/heydamir/unslop.git "$tmp_unslop/unslop"; then
        rm -rf "${TARGET_DIR}/unslop" "$tmp_unslop/unslop/.git"
        cp -R "$tmp_unslop/unslop" "${TARGET_DIR}/unslop"
        echo "  [ext] unslop -> ${TARGET_DIR}/unslop"
      else
        echo "Aviso: falló la clonación de heydamir/unslop."
      fi
      rm -rf "$tmp_unslop"
    fi
  fi

  if [[ "$want_video" -eq 1 ]]; then
    if ask_yn "¿Actualizar HyperFrames oficial (npx hyperframes skills update)?" "N"; then
      npx -y hyperframes skills update || echo "Aviso: falló npx hyperframes skills update."
    fi
    if ask_yn "¿Instalar Remotion Agent Skills (remotion-dev/skills)?" "N"; then
      npx -y skills add remotion-dev/skills -y || echo "Aviso: falló instalación de remotion-dev/skills."
    fi
    if [[ -f "${TARGET_DIR}/video_edit_sound_effects/scripts/install_audio_stack.py" ]]; then
      if ask_yn "¿Instalar Audio Stack Pro (Openverse starter + Clipwing real-sfx + earshot MCP)?" "N"; then
        python3 "${TARGET_DIR}/video_edit_sound_effects/scripts/install_audio_stack.py" --all || echo "Aviso: falló install_audio_stack.py."
      fi
    fi
  fi

  if [[ "$want_all" -eq 1 ]] || ask_yn "¿Deseas revisar/instalar también gstack (garrytan/gstack — 55 skills de QA/Browser/Plan)?" "N"; then
    if [[ "$want_all" -eq 1 ]] && ask_yn "¿Instalar gstack (garrytan/gstack — 55 skills de QA, Browser, Plan, Review, iOS)?" "N"; then
      if git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git "${TARGET_DIR}/gstack"; then
        (cd "${TARGET_DIR}/gstack" && ./setup) || echo "Aviso: falló ./setup de gstack."
      else
        echo "Aviso: falló clonación de garrytan/gstack."
      fi
    elif [[ "$want_all" -eq 0 ]]; then
      if git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git "${TARGET_DIR}/gstack"; then
        (cd "${TARGET_DIR}/gstack" && ./setup) || echo "Aviso: falló ./setup de gstack."
      else
        echo "Aviso: falló clonación de garrytan/gstack."
      fi
    fi
  fi

  echo ""
  echo "Listo: ${COUNT} skill(s) del repositorio instaladas en ${TARGET_DIR}."
  echo "Consulta EXTERNAL_ECOSYSTEM.md y GLOBAL_SKILLS_DIRECTORY.md para instalar Plugins recomendados (EGM, Affinity, UI/UX Pro Max, Canva, Firebase, Flutter)."
}

COUNT=0

if [[ "$INTERACTIVE" -eq 1 ]]; then
  run_interactive
  exit 0
fi

mkdir -p "$TARGET_DIR"

if [[ -n "$SKILL_NAME" ]]; then
  FOUND=""
  for cat in "${CATEGORIES[@]}"; do
    if [[ -f "${REPO_ROOT}/${cat}/${SKILL_NAME}/SKILL.md" ]]; then
      FOUND="${REPO_ROOT}/${cat}/${SKILL_NAME}"
      break
    fi
  done
  if [[ -z "$FOUND" ]]; then
    echo "Error: no se encontró la skill '${SKILL_NAME}'." >&2
    exit 1
  fi
  echo "Instalando skill '${SKILL_NAME}' en ${TARGET_DIR} (modo: ${MODE})..."
  install_one_skill "$FOUND"
  COUNT=1
elif [[ -n "$PACK" ]]; then
  case "$PACK" in
    design) SELECTED_CATS=("ui-ux-and-design") ;;
    video)  SELECTED_CATS=("creative-agency-video" "video-editing" "motion-graphics-styles") ;;
    crm)    SELECTED_CATS=("crm-and-saas" "cloud-deploy-and-security") ;;
    photo)  SELECTED_CATS=("affinity-photo") ;;
    tools)  SELECTED_CATS=("tools") ;;
    all)    SELECTED_CATS=("${CATEGORIES[@]}") ;;
    *) echo "Error: paquete inválido '${PACK}'. Usa: design | video | crm | photo | tools | all" >&2; exit 1 ;;
  esac
  install_categories "${SELECTED_CATS[@]}"
else
  SELECTED_CATS=("${CATEGORIES[@]}")
  if [[ -n "$CATEGORY" ]]; then
    if [[ ! -d "${REPO_ROOT}/${CATEGORY}" ]]; then
      echo "Error: categoría inválida '${CATEGORY}'." >&2
      exit 1
    fi
    SELECTED_CATS=("$CATEGORY")
  fi
  install_categories "${SELECTED_CATS[@]}"
fi

echo ""
echo "Listo: ${COUNT} skill(s) instaladas en ${TARGET_DIR}."
