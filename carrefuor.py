import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print("=" * 70)
print(" ANÁLISE FINANCEIRA - CARREFOUR")
print("=" * 70)

# Usando o ticker do Carrefour França (que tem dados disponíveis)
ticker_certo = "CA.PA"
print(f"\n📊 Usando ticker: {ticker_certo} (Carrefour França - Euronext Paris)")

try:
    # Baixar dados
    carrefour = yf.Ticker(ticker_certo)
    
    # Informações da empresa
    info = carrefour.info
    
    print(f"\n🏢 EMPRESA: {info.get('longName', 'Carrefour SA')}")
    print(f"🌍 País: {info.get('country', 'França')}")
    print(f"🏭 Setor: {info.get('sector', 'N/A')}")
    print(f"📈 Indústria: {info.get('industry', 'N/A')}")
    
    if 'marketCap' in info:
        print(f"💰 Valor de Mercado: € {info['marketCap']/1e9:.2f} bilhões")
    
    # Demonstração de Resultados
    financials = carrefour.financials
    
    if not financials.empty:
        print("\n" + "=" * 70)
        print(" DEMONSTRAÇÃO DE RESULTADOS (últimos 4 anos)")
        print("=" * 70)
        
        # Identificar as métricas disponíveis
        metricas_interesse = [
            'Total Revenue',
            'Gross Profit',
            'Operating Income',
            'Net Income',
            'EBITDA'
        ]
        
        dados_mostrar = []
        for metrica in metricas_interesse:
            if metrica in financials.index:
                valores = financials.loc[metrica].head(4)
                dados_mostrar.append({
                    'Métrica': metrica,
                    'Anos': [str(a)[:4] for a in valores.index],
                    'Valores': valores.values / 1e6  # em milhões
                })
        
        if dados_mostrar:
            for dado in dados_mostrar:
                print(f"\n📌 {dado['Métrica']} (€ milhões):")
                for ano, valor in zip(dado['Anos'], dado['Valores']):
                    print(f"   {ano}: € {valor:,.0f} milhões")
        
        # ============================================
        # GRÁFICO 1: Evolução da Receita
        # ============================================
        if 'Total Revenue' in financials.index:
            receitas = financials.loc['Total Revenue'].head(5)
            anos_receita = [str(a)[:4] for a in receitas.index]
            valores_receita = receitas.values / 1e9  # em bilhões
            
            fig, axes = plt.subplots(2, 2, figsize=(14, 10))
            fig.suptitle('Análise Financeira - Carrefour', fontsize=16, fontweight='bold')
            
            # Gráfico 1: Receita
            ax1 = axes[0, 0]
            cores = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E']
            barras = ax1.bar(anos_receita, valores_receita, color=cores[:len(anos_receita)], edgecolor='black')
            ax1.set_xlabel('Ano Fiscal', fontsize=11)
            ax1.set_ylabel('Receita (€ Bilhões)', fontsize=11)
            ax1.set_title('Evolução da Receita Total', fontsize=12, fontweight='bold')
            ax1.grid(True, alpha=0.3)
            
            # Adicionar valores nas barras
            for barra, valor in zip(barras, valores_receita):
                ax1.text(barra.get_x() + barra.get_width()/2, barra.get_height() + 0.5,
                        f'€{valor:.1f}B', ha='center', fontsize=10, fontweight='bold')
            
            # Gráfico 2: Margens
            ax2 = axes[0, 1]
            if 'Gross Profit' in financials.index and 'Total Revenue' in financials.index:
                lucro_bruto = financials.loc['Gross Profit'].head(4)
                margem_bruta = (lucro_bruto / receitas.head(4)) * 100
                
                if 'Net Income' in financials.index:
                    lucro_liquido = financials.loc['Net Income'].head(4)
                    margem_liquida = (lucro_liquido / receitas.head(4)) * 100
                    
                    anos_margem = [str(a)[:4] for a in margem_bruta.index]
                    
                    ax2.plot(anos_margem, margem_bruta.values, 'o-', label='Margem Bruta', linewidth=2, markersize=8, color='#2E86AB')
                    ax2.plot(anos_margem, margem_liquida.values, 's-', label='Margem Líquida', linewidth=2, markersize=8, color='#F18F01')
                    ax2.set_xlabel('Ano Fiscal', fontsize=11)
                    ax2.set_ylabel('Margem (%)', fontsize=11)
                    ax2.set_title('Evolução das Margens', fontsize=12, fontweight='bold')
                    ax2.legend()
                    ax2.grid(True, alpha=0.3)
                    ax2.axhline(y=0, color='black', linestyle='--', linewidth=0.5)
            
            # Gráfico 3: Lucros
            ax3 = axes[1, 0]
            metricas_lucro = []
            cores_lucro = []
            
            if 'Gross Profit' in financials.index:
                lucro_b = financials.loc['Gross Profit'].head(4)
                metricas_lucro.append(lucro_b.values / 1e6)
                cores_lucro.append('#A23B72')
                label_lucro = ['Lucro Bruto']
            else:
                label_lucro = []
            
            if 'Net Income' in financials.index:
                lucro_l = financials.loc['Net Income'].head(4)
                metricas_lucro.append(lucro_l.values / 1e6)
                cores_lucro.append('#F18F01')
                label_lucro.append('Lucro Líquido')
            
            if metricas_lucro:
                x = np.arange(len(anos_receita[:4]))
                width = 0.35
                for i, (metrica, cor, label) in enumerate(zip(metricas_lucro, cores_lucro, label_lucro)):
                    ax3.bar(x + i*width, metrica, width, label=label, color=cor, edgecolor='black')
                
                ax3.set_xlabel('Ano Fiscal', fontsize=11)
                ax3.set_ylabel('Valor (€ Milhões)', fontsize=11)
                ax3.set_title('Lucros', fontsize=12, fontweight='bold')
                ax3.set_xticks(x + width/2)
                ax3.set_xticklabels(anos_receita[:4], rotation=45)
                ax3.legend()
                ax3.grid(True, alpha=0.3)
            
            # Gráfico 4: Crescimento
            ax4 = axes[1, 1]
            crescimento = valores_receita[:-1] - valores_receita[1:]
            crescimento_percentual = (crescimento / valores_receita[1:]) * 100
            anos_crescimento = anos_receita[1:]
            
            cores_cresc = ['#C73E1D' if x < 0 else '#6A994E' for x in crescimento_percentual]
            barras_cresc = ax4.bar(anos_crescimento, crescimento_percentual, color=cores_cresc, edgecolor='black')
            ax4.set_xlabel('Ano Fiscal', fontsize=11)
            ax4.set_ylabel('Crescimento (%)', fontsize=11)
            ax4.set_title('Crescimento Anual da Receita', fontsize=12, fontweight='bold')
            ax4.axhline(y=0, color='black', linestyle='--', linewidth=1)
            ax4.grid(True, alpha=0.3)
            
            # Adicionar valores nas barras
            for barra, valor in zip(barras_cresc, crescimento_percentual):
                ax4.text(barra.get_x() + barra.get_width()/2, barra.get_height() + (1 if valor > 0 else -3),
                        f'{valor:.1f}%', ha='center', fontsize=9, fontweight='bold')
            
            plt.tight_layout()
            plt.savefig('analise_carrefour_completa.png', dpi=150, bbox_inches='tight')
            print("\n" + "=" * 70)
            print(" GRÁFICOS GERADOS COM SUCESSO!")
            print("=" * 70)
            print("📁 Arquivo salvo: analise_carrefour_completa.png")
            plt.show()
        
        # ============================================
        # ANÁLISE RESUMIDA
        # ============================================
        print("\n" + "=" * 70)
        print(" RESUMO DA ANÁLISE")
        print("=" * 70)
        
        if 'Total Revenue' in financials.index:
            receita_mais_recente = receitas.iloc[0] / 1e9
            receita_anterior = receitas.iloc[1] / 1e9 if len(receitas) > 1 else None
            
            print(f"\n📊 Receita mais recente: € {receita_mais_recente:.2f} bilhões")
            if receita_anterior:
                variacao = ((receita_mais_recente - receita_anterior) / receita_anterior) * 100
                if variacao > 0:
                    print(f"📈 Crescimento anual: +{variacao:.1f}%")
                else:
                    print(f"📉 Crescimento anual: {variacao:.1f}%")
        
        if 'Net Income' in financials.index:
            lucro_recente = financials.loc['Net Income'].iloc[0] / 1e6
            print(f"💰 Lucro líquido mais recente: € {lucro_recente:.0f} milhões")
        
    else:
        print("❌ Não foi possível obter as demonstrações financeiras")
        
except Exception as e:
    print(f"❌ Erro: {e}")

print("\n" + "=" * 70)
print(" Análise concluída!")
print("=" * 70)
print("\n💡 Para dados do Carrefour Brasil (CRFB3.SA),")
print("   acesse: https://www.grupocarrefourbrasil.com.br/relacoes-com-investidores")