import streamlit as st
import pandas as pd

# Configuração de Página
st.set_page_config(page_title="NandoVOX | Comércio de Implementos", layout="wide")

st.title("🤝 NandoVOX - Inteligência de Compra e Venda")
st.subheader("Gestão de Margem e Avaliação de Seminovos")

with st.expander("📝 Nova Avaliação de Entrada (Troca)", expanded=True):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        modelo = st.selectbox("Modelo", ["Sider 3 Eixos", "Graneleiro LS", "Caçamba Basculante", "Câmara Fria"])
        ano = st.number_input("Ano de Fabricação", min_value=2000, max_value=2026, value=2018)
        preco_fipe = st.number_input("Valor de Tabela (R$)", min_value=0.0, value=80000.0)

    with col2:
        estado_pneus = st.slider("Estado dos Pneus (%)", 0, 100, 50)
        estado_assoalho = st.selectbox("Estado do Assoalho/Chassi", ["Excelente", "Bom", "Regular", "Ruim (Reforma)"])
        documentacao = st.radio("Documentação", ["Em dia", "Atrasada/Multas"])

    with col3:
        custo_reforma = st.number_input("Estimativa de Reforma (R$)", min_value=0.0, value=5000.0)
        margem_desejada = st.slider("Margem de Lucro Alvo (%)", 5, 30, 15)

# --- LÓGICA DE PRECIFICAÇÃO (O Coração do Negócio) ---
# Cálculo de depreciação técnica
depreciacao = 0
if estado_pneus < 40: depreciacao += 6000 # Custo de recape/troca
if estado_assoalho == "Ruim (Reforma)": depreciacao += 8000
if documentacao == "Atrasada/Multas": depreciacao += 2000

valor_max_compra = preco_fipe - depreciacao - custo_reforma - (preco_fipe * 0.1) # 10% de gordura de negociação
preco_venda_sugerido = (valor_max_compra + custo_reforma) * (1 + (margem_desejada/100))

# --- EXIBIÇÃO DE RESULTADOS ---
st.write("---")
res1, res2, res3 = st.columns(3)

with res1:
    st.metric("Máximo para Compra/Troca", f"R$ {valor_max_compra:,.2f}")
    st.caption("Valor seguro para não perder margem.")

with res2:
    st.metric("Sugestão de Venda", f"R$ {preco_venda_sugerido:,.2f}", delta=f"{margem_desejada}% de lucro")
    st.caption("Preço competitivo de mercado.")

with res3:
    lucro_estimado = preco_venda_sugerido - valor_max_compra - custo_reforma
    st.metric("Lucro Líquido Previsto", f"R$ {lucro_estimado:,.2f}")

# --- GERADOR DE LAUDO ---
if st.button("📄 Gerar Laudo para o Cliente"):
    st.success("Laudo técnico gerado! Você pode enviar este resumo pelo WhatsApp para o cliente.")
    st.info(f"OFERTA NandoVOX: O modelo {modelo} ({ano}) foi avaliado em R$ {valor_max_compra:,.2f} considerando o estado atual.")