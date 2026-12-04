import os
import matplotlib.pyplot as plt
import numpy as np

# Configuração global Dark Mode (#0D1117 - GitHub Dark)
plt.style.use('dark_background')

def criar_grafico_roi():
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#0D1117')
    ax.set_facecolor('#0D1117')

    mercados = [
        'Airdrop Farming & Web3',
        'Nicho Hot & iGaming',
        'Growth & Postagens em Massa',
        'Tráfego Pago & Contingência',
        'Web Scraping & BI',
        'E-Commerce & Marketplaces'
    ]
    roi_max = [5000, 2000, 1000, 500, 400, 300]
    labels = ['500% a 5.000%+', '500% a 2.000%+', '300% a 1.000%+', '100% a 500%+', '200% a 400%+', '150% a 300%']

    # Inverter ordem para exibição top-down
    y_pos = np.arange(len(mercados))
    mercados = mercados[::-1]
    roi_max = roi_max[::-1]
    labels = labels[::-1]

    cores = ['#8B0000', '#A81C1C', '#C63838', '#E45454', '#F06868', '#FF7B7B']

    bars = ax.barh(y_pos, roi_max, color=cores, height=0.55, edgecolor='#FF7B7B', linewidth=0.8)

    for bar, label in zip(bars, labels):
        w = bar.get_width()
        ax.text(w + 100, bar.get_y() + bar.get_height()/2, label,
                va='center', ha='left', color='#FFFFFF', fontweight='bold', fontsize=10)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(mercados, fontsize=11, fontweight='bold', color='#E6EDF3')
    ax.set_xlabel('Estimativa de Retorno sobre Investimento (ROI %)', fontsize=11, fontweight='bold', color='#8B949E')
    ax.set_title('Matriz de ROI Estimado por Segmento Operacional', fontsize=14, fontweight='bold', color='#FF7B7B', pad=20, loc='left')
    ax.set_xlim(0, 5800)
    ax.xaxis.grid(True, linestyle='--', alpha=0.2, color='#8B949E')
    ax.yaxis.grid(False)

    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    ax.spines['left'].set_color('#30363D')
    ax.spines['bottom'].set_color('#30363D')

    ax.text(0, -0.15, 'Fonte: Análise Estratégica de Isolamento de Ambientes Virtuais (saida-v2.md)', 
            transform=ax.transAxes, fontsize=8, fontstyle='italic', color='#8B949E')

    plt.tight_layout()
    plt.savefig('/workspace/scratch/roi_mercados_darkmode.png', dpi=200, bbox_inches='tight', facecolor='#0D1117')
    plt.close()

def criar_grafico_capex_opex():
    fig, ax = plt.subplots(figsize=(9, 5.5), facecolor='#0D1117')
    ax.set_facecolor('#0D1117')

    categorias = ['Aporte Inicial (CapEx)', 'Manutenção / Recarga', 'Risco de Banimento (Perda)']
    fisico = [35000, 1500, 100]  # em R$ ou escala %
    nuvem = [0, 250, 5]

    x = np.arange(len(categorias))
    width = 0.35

    rects1 = ax.bar(x - width/2, fisico, width, label='Hardware Físico (30-50 aparelhos)', color='#8B0000', edgecolor='#FF4D4D')
    rects2 = ax.bar(x + width/2, nuvem, width, label='Cloud Phones (DuoPlus/PhoneGrid)', color='#FF7B7B', edgecolor='#FFFFFF')

    ax.set_ylabel('Custo Estimado (R$)', fontsize=11, fontweight='bold', color='#8B949E')
    ax.set_title('Comparativo Financeiro: Hardware Físico vs. Cloud Phones', fontsize=13, fontweight='bold', color='#FF7B7B', pad=20, loc='left')
    ax.set_xticks(x)
    ax.set_xticklabels(categorias, fontsize=10, fontweight='bold', color='#E6EDF3')
    ax.legend(facecolor='#161B22', edgecolor='#30363D', labelcolor='#E6EDF3')

    ax.yaxis.grid(True, linestyle='--', alpha=0.2, color='#8B949E')
    ax.xaxis.grid(False)

    for bar in rects1:
        h = bar.get_height()
        ax.annotate(f'R$ {h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, color='#FF8080')

    for bar in rects2:
        h = bar.get_height()
        ax.annotate(f'R$ {h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, color='#FFFFFF')

    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    ax.spines['left'].set_color('#30363D')
    ax.spines['bottom'].set_color('#30363D')

    plt.tight_layout()
    plt.savefig('/workspace/scratch/capex_vs_opex_darkmode.png', dpi=200, bbox_inches='tight', facecolor='#0D1117')
    plt.close()

def criar_grafico_funil_ravenbot():
    fig, ax = plt.subplots(figsize=(9, 5.5), facecolor='#0D1117')
    ax.set_facecolor('#0D1117')

    etapas = ['Faturamento Bruto', 'Receita Gerada (Pix)', 'Receita Liquidada', 'Investimento Mídia']
    valores = [84135.34, 66915.00, 51000.00, 13783.78]
    cores = ['#FF7B7B', '#E45454', '#C63838', '#8B0000']

    bars = ax.bar(etapas, valores, color=cores, width=0.5, edgecolor='#FFFFFF', linewidth=0.5)

    ax.set_ylabel('Valor Acumulado (R$)', fontsize=11, fontweight='bold', color='#8B949E')
    ax.set_title('Desempenho de Conversão e Liquidação Pix (RavenBot - 47 Dias)', fontsize=13, fontweight='bold', color='#FF7B7B', pad=20, loc='left')
    ax.yaxis.grid(True, linestyle='--', alpha=0.2, color='#8B949E')
    ax.xaxis.grid(False)

    for bar in bars:
        h = bar.get_height()
        ax.annotate(f'R$ {h:,.2f}', xy=(bar.get_x() + bar.get_width()/2, h),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, fontweight='bold', color='#FFFFFF')

    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    ax.spines['left'].set_color('#30363D')
    ax.spines['bottom'].set_color('#30363D')

    ax.text(0, -0.15, 'Métricas Reais: Taxa de Conversão Pix = 77,5% | ROI de Mídia = 3.7x', 
            transform=ax.transAxes, fontsize=9, fontstyle='italic', color='#FF7B7B')

    plt.tight_layout()
    plt.savefig('/workspace/scratch/funil_ravenbot_darkmode.png', dpi=200, bbox_inches='tight', facecolor='#0D1117')
    plt.close()

if __name__ == '__main__':
    os.makedirs('/workspace/scratch', exist_ok=True)
    criar_grafico_roi()
    criar_grafico_capex_opex()
    criar_grafico_funil_ravenbot()
    print("Todos os gráficos foram gerados com sucesso em /workspace/scratch/")
