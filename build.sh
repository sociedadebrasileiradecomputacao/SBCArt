#!/usr/bin/env bash
# ==============================================================================
# build.sh - Script de compilação e verificação do template SBCArt
# Sociedade Brasileira de Computação (SBC)
# ==============================================================================
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo "================================================================================"
echo " SBCArt: Construção e Validação do Modelo Oficial de Artigos da SBC"
echo "================================================================================"

echo ""
echo "[1/3] Gerando modelos Microsoft Word (.docx)..."
if command -v python3 >/dev/null 2>&1; then
    python3 tools/construir_SBCArt.py
    echo "  ✓ Modelos DOCX gerados com sucesso na pasta docx/."
else
    echo "  ! python3 não encontrado; pulando geração de DOCX."
fi

echo ""
echo "[2/3] Compilando documentos de exemplo LaTeX (.tex)..."
EXAMPLES=("exemplo_SBCArt" "exemplo_SBCArt_en" "exemplo_SBCArt_es" "exemplo_SBCArt_2col" "exemplo_SBCArt_doubleblind")

(
    cd "$DIR/latex"
    for ex in "${EXAMPLES[@]}"; do
        if [ -f "$ex.tex" ]; then
            echo "  -> Compilando latex/$ex.tex..."
            pdflatex -interaction=nonstopmode "$ex.tex" > /dev/null
            bibtex "$ex" > /dev/null 2>&1 || true
            pdflatex -interaction=nonstopmode "$ex.tex" > /dev/null
            pdflatex -interaction=nonstopmode "$ex.tex" > /dev/null
            echo "     ✓ latex/$ex.pdf gerado com sucesso."
        fi
    done
    rm -f *.aux *.bbl *.blg *.log *.out *.upa *.upb *.toc *.lof *.lot *.fls *.fdb_latexmk *.synctex.gz
)

echo ""
echo "[3/3] Executando checagens automáticas de acessibilidade (a11y)..."
if [ -f "tools/a11y.py" ] && [ -f "latex/exemplo_SBCArt.pdf" ]; then
    python3 tools/a11y.py latex/exemplo_SBCArt.pdf
fi

# Limpeza de artefatos temporários do Python e do SO
find "$DIR" -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
find "$DIR" -name "*.pyc" -delete 2>/dev/null || true
find "$DIR" -name ".DS_Store" -delete 2>/dev/null || true

echo "================================================================================"
echo " Concluído! Todos os artefatos do SBCArt estão prontos."
echo "================================================================================"
