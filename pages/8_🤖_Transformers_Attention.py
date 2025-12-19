import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Transformers & Attention Mechanisms",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@400;500;600;700&display=swap');

.main-header {
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    padding: 2rem;
    border-radius: 15px;
    margin-bottom: 2rem;
    text-align: center;
    color: white;
}

.arabic-text {
    font-family: 'Tajawal', sans-serif;
    direction: rtl;
    text-align: right;
}

.english-text {
    font-family: 'Poppins', sans-serif;
}

.transformer-card {
    background: linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #0284c7;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.attention-card {
    background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #f59e0b;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.tft-card {
    background: linear-gradient(135deg, #ddd6fe 0%, #c4b5fd 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #7c3aed;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.advantage-card {
    background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #10b981;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.formula-box {
    background: linear-gradient(135deg, #faf5ff 0%, #f3e8ff 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border: 2px solid #9f7aea;
    margin: 1rem 0;
    text-align: center;
}

.warning-box {
    background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #ef4444;
    margin: 1rem 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%);
    border-radius: 8px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1 style="margin:0; font-size: 2.5rem;">🤖 Transformers & Attention Mechanisms</h1>
    <h2 class="arabic-text" style="margin:0.5rem 0;">المحولات وآليات الانتباه</h2>
    <p style="margin-top: 1rem; opacity: 0.9;">Built-in Interpretability for Economic Forecasting</p>
</div>
""", unsafe_allow_html=True)

# Introduction
st.markdown("""
<div class="transformer-card">
    <h3>🧠 The Attention Revolution / ثورة الانتباه</h3>
    <p class="english-text">
        <strong>Transformers</strong> have revolutionized deep learning with their 
        <em>attention mechanisms</em> that provide built-in interpretability.
    </p>
    <p class="arabic-text">
        أحدثت <strong>المحولات</strong> ثورة في التعلم العميق من خلال 
        <em>آليات الانتباه</em> التي توفر قابلية تفسير مدمجة.
    </p>
</div>
""", unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Attention Basics | أساسيات الانتباه",
    "📊 TFT Architecture | بنية TFT",
    "⚖️ Interpretable Components | المكونات القابلة للتفسير",
    "💹 Economic Applications | التطبيقات الاقتصادية"
])

with tab1:
    st.markdown("## 🎯 Self-Attention Mechanism / آلية الانتباه الذاتي")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="attention-card">
            <h4>💡 Core Idea / الفكرة الأساسية</h4>
            <p class="english-text">
                Self-attention allows each position to <strong>"attend to"</strong> all other positions, 
                learning which time steps are most relevant for prediction.
            </p>
            <p class="arabic-text">
                يسمح الانتباه الذاتي لكل موقع <strong>"بالانتباه"</strong> إلى جميع المواقع الأخرى، 
                لتعلم أي الخطوات الزمنية أكثر صلة بالتنبؤ.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Attention formula
        st.markdown("""
        <div class="formula-box">
            <h4>Scaled Dot-Product Attention</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right) V
        """)
        
        st.markdown("""
        **Where:**
        - $Q$: Query matrix (what we're looking for)
        - $K$: Key matrix (what we're matching against)
        - $V$: Value matrix (what we retrieve)
        - $d_k$: Dimension of keys (scaling factor)
        """)
        
        st.markdown("""
        <div class="arabic-text">
        <p><strong>حيث:</strong></p>
        <ul>
            <li>$Q$: مصفوفة الاستعلام (ما نبحث عنه)</li>
            <li>$K$: مصفوفة المفاتيح (ما نقارن به)</li>
            <li>$V$: مصفوفة القيم (ما نسترجعه)</li>
            <li>$d_k$: بُعد المفاتيح (عامل التحجيم)</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Attention heatmap visualization
        np.random.seed(42)
        seq_len = 12
        
        # Simulate attention weights for economic time series
        attention_weights = np.random.rand(seq_len, seq_len)
        # Make it more realistic - recent steps get more attention
        for i in range(seq_len):
            for j in range(seq_len):
                attention_weights[i, j] *= np.exp(-0.2 * abs(i - j))
        
        # Normalize rows
        attention_weights = attention_weights / attention_weights.sum(axis=1, keepdims=True)
        
        # Add seasonal pattern
        attention_weights[:, 0] += 0.1  # First month important
        attention_weights[:, 3] += 0.08  # Quarter pattern
        attention_weights = attention_weights / attention_weights.sum(axis=1, keepdims=True)
        
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        
        fig_attention = go.Figure(data=go.Heatmap(
            z=attention_weights,
            x=months,
            y=months,
            colorscale='YlOrRd',
            showscale=True,
            colorbar=dict(title='Attention<br>Weight')
        ))
        
        fig_attention.update_layout(
            title="Self-Attention Weights: Monthly GDP Forecast",
            xaxis_title="Key (Source Month)",
            yaxis_title="Query (Target Month)",
            paper_bgcolor='rgba(0,0,0,0)',
            height=450
        )
        
        st.plotly_chart(fig_attention, use_container_width=True)
        
        st.markdown("""
        <div class="attention-card">
            <p class="english-text">
                <strong>Reading the heatmap:</strong> Each row shows which past months the model 
                "attends to" when making predictions. Brighter = more attention.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Multi-head attention
    st.markdown("### 🔀 Multi-Head Attention / الانتباه متعدد الرؤوس")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="transformer-card">
            <h4>Why Multiple Heads? / لماذا رؤوس متعددة؟</h4>
            <p class="english-text">
                Different heads can learn to attend to <strong>different aspects</strong>:
            </p>
            <ul class="english-text">
                <li><strong>Head 1:</strong> Short-term momentum patterns</li>
                <li><strong>Head 2:</strong> Seasonal cycles (quarterly, annual)</li>
                <li><strong>Head 3:</strong> Long-term trends</li>
                <li><strong>Head 4:</strong> Cross-variable dependencies</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.latex(r"""
        \text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, ..., \text{head}_h) W^O
        """)
        
        st.latex(r"""
        \text{where } \text{head}_i = \text{Attention}(QW_i^Q, KW_i^K, VW_i^V)
        """)
        
        # Multi-head visualization
        fig_multihead = make_subplots(rows=1, cols=4, 
                                       subplot_titles=['Head 1: Short-term', 'Head 2: Seasonal', 
                                                      'Head 3: Trend', 'Head 4: Cross-var'])
        
        # Different attention patterns for each head
        np.random.seed(123)
        patterns = []
        
        # Head 1: Recent focus
        h1 = np.zeros((6, 6))
        for i in range(6):
            for j in range(6):
                h1[i, j] = np.exp(-0.8 * abs(i - j))
        patterns.append(h1 / h1.sum(axis=1, keepdims=True))
        
        # Head 2: Seasonal (quarterly)
        h2 = np.zeros((6, 6))
        for i in range(6):
            for j in range(6):
                if (i - j) % 3 == 0:
                    h2[i, j] = 0.5
                h2[i, j] += 0.1
        patterns.append(h2 / h2.sum(axis=1, keepdims=True))
        
        # Head 3: Uniform (long-term)
        h3 = np.ones((6, 6)) * 0.15 + 0.05 * np.random.rand(6, 6)
        patterns.append(h3 / h3.sum(axis=1, keepdims=True))
        
        # Head 4: Block diagonal (cross-variable)
        h4 = np.eye(6) * 0.3 + 0.1
        patterns.append(h4 / h4.sum(axis=1, keepdims=True))
        
        colors = ['Blues', 'Oranges', 'Greens', 'Purples']
        
        for i, (pattern, color) in enumerate(zip(patterns, colors)):
            fig_multihead.add_trace(
                go.Heatmap(z=pattern, colorscale=color, showscale=False),
                row=1, col=i+1
            )
        
        fig_multihead.update_layout(
            height=250,
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_multihead, use_container_width=True)

with tab2:
    st.markdown("## 📊 Temporal Fusion Transformer (TFT) / المحول الزمني للدمج")
    
    st.markdown("""
    <div class="tft-card">
        <h4>🏆 State-of-the-Art for Interpretable Forecasting</h4>
        <p class="english-text">
            The <strong>Temporal Fusion Transformer</strong> (Lim et al., 2021) combines 
            high accuracy with <em>built-in interpretability</em> through multiple mechanisms.
        </p>
        <p class="arabic-text">
            يجمع <strong>المحول الزمني للدمج</strong> (Lim et al., 2021) بين 
            الدقة العالية و<em>قابلية التفسير المدمجة</em> من خلال آليات متعددة.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Architecture diagram
    st.markdown("### 🏗️ TFT Architecture Components / مكونات بنية TFT")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Architecture flow diagram
        fig_arch = go.Figure()
        
        # Boxes for components
        components = [
            ('Variable Selection\nNetworks', 0, 0, '#ddd6fe'),
            ('Static Covariate\nEncoders', 1, 0, '#c4b5fd'),
            ('LSTM Encoder', 0, 1, '#bae6fd'),
            ('LSTM Decoder', 1, 1, '#bae6fd'),
            ('Temporal Self-Attention', 0.5, 2, '#fde68a'),
            ('Position-wise\nFeedforward', 0.5, 3, '#a7f3d0'),
            ('Quantile Outputs', 0.5, 4, '#fecaca')
        ]
        
        for name, x, y, color in components:
            fig_arch.add_shape(
                type="rect",
                x0=x-0.4, x1=x+0.4, y0=y-0.3, y1=y+0.3,
                fillcolor=color,
                line=dict(color='#374151', width=2)
            )
            fig_arch.add_annotation(
                x=x, y=y, text=name,
                showarrow=False,
                font=dict(size=10)
            )
        
        # Arrows
        arrows = [
            (0, 0.3, 0, 0.7),    # VSN to LSTM Encoder
            (1, 0.3, 1, 0.7),    # Static to LSTM Decoder
            (0, 1.3, 0.5, 1.7),  # Encoder to Attention
            (1, 1.3, 0.5, 1.7),  # Decoder to Attention
            (0.5, 2.3, 0.5, 2.7),  # Attention to FFN
            (0.5, 3.3, 0.5, 3.7),  # FFN to Output
        ]
        
        for x0, y0, x1, y1 in arrows:
            fig_arch.add_annotation(
                x=x1, y=y1, ax=x0, ay=y0,
                xref="x", yref="y", axref="x", ayref="y",
                showarrow=True, arrowhead=2, arrowsize=1,
                arrowwidth=2, arrowcolor='#6366f1'
            )
        
        fig_arch.update_layout(
            title="TFT Architecture Overview",
            xaxis=dict(visible=False, range=[-0.6, 1.6]),
            yaxis=dict(visible=False, range=[-0.5, 4.5]),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#faf5ff',
            height=500,
            showlegend=False
        )
        
        st.plotly_chart(fig_arch, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div class="advantage-card">
            <h4>✨ Key Features</h4>
            <ol class="english-text">
                <li><strong>Variable Selection:</strong> Learns which inputs matter</li>
                <li><strong>Static Covariates:</strong> Handles time-invariant features</li>
                <li><strong>Multi-horizon:</strong> Direct multi-step forecasts</li>
                <li><strong>Uncertainty:</strong> Quantile predictions</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="advantage-card arabic-text">
            <h4>✨ الميزات الرئيسية</h4>
            <ol>
                <li><strong>اختيار المتغيرات:</strong> يتعلم أي المدخلات مهمة</li>
                <li><strong>المتغيرات الثابتة:</strong> يعالج الخصائص الثابتة زمنياً</li>
                <li><strong>متعدد الآفاق:</strong> تنبؤات مباشرة متعددة الخطوات</li>
                <li><strong>عدم اليقين:</strong> تنبؤات الكميات</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    # Variable Selection Network
    st.markdown("### 🎚️ Variable Selection Network (VSN) / شبكة اختيار المتغيرات")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="formula-box">
            <h4>Gating Mechanism</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        v_t = \text{Softmax}(\text{GRN}_v(\xi_t, c_s))
        """)
        
        st.latex(r"""
        \tilde{\xi}_t = \sum_{j=1}^{n_x} v_t^{(j)} \cdot \text{GRN}_\xi^{(j)}(\xi_t^{(j)})
        """)
        
        st.markdown("""
        **Interpretation:**
        - $v_t^{(j)}$: Selection weight for variable $j$ at time $t$
        - GRN: Gated Residual Network
        - $c_s$: Static context vector
        - **Sum of weights = 1** → Direct importance ranking
        """)
    
    with col2:
        # Variable selection visualization
        variables = ['GDP', 'Inflation', 'Interest Rate', 'Unemployment', 'Oil Price', 'Exchange Rate']
        selection_weights = [0.28, 0.22, 0.18, 0.15, 0.10, 0.07]
        
        fig_vsn = go.Figure(data=[
            go.Bar(
                x=selection_weights,
                y=variables,
                orientation='h',
                marker=dict(
                    color=selection_weights,
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title='Weight')
                ),
                text=[f'{w:.0%}' for w in selection_weights],
                textposition='outside'
            )
        ])
        
        fig_vsn.update_layout(
            title="VSN: Variable Selection Weights",
            xaxis_title="Selection Weight",
            yaxis_title="Variable",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#ddd6fe',
            height=350
        )
        
        st.plotly_chart(fig_vsn, use_container_width=True)

with tab3:
    st.markdown("## ⚖️ Interpretable Attention Components / مكونات الانتباه القابلة للتفسير")
    
    st.markdown("""
    <div class="attention-card">
        <h4>🎯 Attention Weights ≈ Importance Scores / أوزان الانتباه ≈ درجات الأهمية</h4>
        <p class="english-text">
            Unlike post-hoc XAI methods, attention weights are <strong>intrinsic</strong> 
            to the model and directly show which inputs influence outputs.
        </p>
        <p class="arabic-text">
            على عكس طرق XAI اللاحقة، أوزان الانتباه <strong>جوهرية</strong> 
            للنموذج وتُظهر مباشرة أي المدخلات تؤثر على المخرجات.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Temporal Attention Patterns")
        
        # Time series with attention overlay
        np.random.seed(42)
        n_points = 100
        
        # Simulated GDP growth
        t = np.linspace(0, 10, n_points)
        gdp = 2 + 0.5 * np.sin(2 * np.pi * t / 4) + 0.3 * np.random.randn(n_points)
        gdp = np.cumsum(gdp) / 10
        
        # Attention weights (focusing on recent and seasonal)
        attention = np.zeros(n_points)
        attention[-20:] = np.linspace(0.3, 1, 20)  # Recent focus
        attention[::12] += 0.4  # Annual pattern
        attention = attention / attention.max()
        
        fig_temporal = make_subplots(rows=2, cols=1, 
                                      subplot_titles=('GDP Growth', 'Attention Weights'),
                                      row_heights=[0.6, 0.4])
        
        fig_temporal.add_trace(
            go.Scatter(x=list(range(n_points)), y=gdp, mode='lines',
                      name='GDP', line=dict(color='#4facfe', width=2)),
            row=1, col=1
        )
        
        fig_temporal.add_trace(
            go.Bar(x=list(range(n_points)), y=attention,
                   name='Attention', marker_color='#f59e0b'),
            row=2, col=1
        )
        
        fig_temporal.update_layout(
            height=450,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#f0f9ff',
            showlegend=False
        )
        
        st.plotly_chart(fig_temporal, use_container_width=True)
    
    with col2:
        st.markdown("### 🔄 Static vs Temporal Attention")
        
        st.markdown("""
        <div class="transformer-card">
            <h4>🏢 Static Attention / الانتباه الثابت</h4>
            <p class="english-text">
                For time-invariant features like <em>industry sector</em>, 
                <em>country</em>, or <em>company size</em>.
            </p>
            <p class="arabic-text">
                للخصائص الثابتة زمنياً مثل <em>قطاع الصناعة</em>، 
                <em>البلد</em>، أو <em>حجم الشركة</em>.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Static feature importance
        static_features = ['Industry', 'Region', 'Company Size', 'Rating']
        static_weights = [0.35, 0.30, 0.20, 0.15]
        
        fig_static = go.Figure(data=[
            go.Pie(
                labels=static_features,
                values=static_weights,
                hole=0.4,
                marker_colors=['#4facfe', '#00f2fe', '#f093fb', '#f5576c']
            )
        ])
        
        fig_static.update_layout(
            title="Static Covariate Importance",
            paper_bgcolor='rgba(0,0,0,0)',
            height=300
        )
        
        st.plotly_chart(fig_static, use_container_width=True)
    
    # Attention vs SHAP comparison
    st.markdown("### ⚖️ Attention vs Post-hoc XAI / الانتباه مقابل XAI اللاحق")
    
    comparison_data = {
        'Aspect': ['Computation', 'Fidelity', 'Model-Agnostic', 'Temporal', 'Causality'],
        'الجانب': ['الحساب', 'الدقة', 'مستقل عن النموذج', 'الزمنية', 'السببية'],
        'Attention Weights': ['Built-in (free)', 'Perfect (by design)', 'No (Transformer only)', 
                             'Native support', 'Correlation only'],
        'SHAP/LIME': ['Expensive (post-hoc)', 'Approximation', 'Yes (any model)',
                      'Needs adaptation', 'Correlation only']
    }
    
    df_comp = pd.DataFrame(comparison_data)
    
    fig_comp = go.Figure(data=[go.Table(
        header=dict(
            values=['<b>Aspect</b>', '<b>الجانب</b>', '<b>Attention</b>', '<b>SHAP/LIME</b>'],
            fill_color='#4facfe',
            font=dict(color='white', size=13),
            align='center'
        ),
        cells=dict(
            values=[df_comp[col] for col in df_comp.columns],
            fill_color=[['#e0f2fe', '#bae6fd'] * 3],
            align=['center', 'center', 'left', 'left'],
            font=dict(size=12),
            height=30
        )
    )])
    
    fig_comp.update_layout(height=250)
    st.plotly_chart(fig_comp, use_container_width=True)
    
    # Caution about attention
    st.markdown("""
    <div class="warning-box">
        <h4>⚠️ Caution: Attention ≠ Explanation / تحذير: الانتباه ≠ التفسير</h4>
        <p class="english-text">
            Research shows attention weights don't always reflect true feature importance 
            (Jain & Wallace, 2019). They show <em>what the model looks at</em>, 
            not necessarily <em>what it relies on</em>.
        </p>
        <p class="arabic-text">
            تُظهر الأبحاث أن أوزان الانتباه لا تعكس دائماً الأهمية الحقيقية للمتغيرات 
            (Jain & Wallace, 2019). إنها تُظهر <em>ما ينظر إليه النموذج</em>، 
            وليس بالضرورة <em>ما يعتمد عليه</em>.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab4:
    st.markdown("## 💹 Economic Forecasting Applications / تطبيقات التنبؤ الاقتصادي")
    
    st.markdown("""
    <div class="tft-card">
        <h4>🏆 Electricity & Energy Forecasting / تنبؤ الكهرباء والطاقة</h4>
        <p class="english-text">
            TFT achieved <strong>state-of-the-art</strong> results on electricity demand forecasting, 
            with interpretable outputs showing attention on weather, holidays, and historical patterns.
        </p>
        <p class="arabic-text">
            حقق TFT نتائج <strong>متقدمة</strong> في التنبؤ بالطلب على الكهرباء، 
            مع مخرجات قابلة للتفسير تُظهر الانتباه للطقس والعطلات والأنماط التاريخية.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Multi-Horizon Forecast with Uncertainty")
        
        # Multi-horizon forecast visualization
        np.random.seed(42)
        
        # Historical data
        hist_len = 50
        forecast_len = 14
        
        t_hist = np.arange(hist_len)
        t_forecast = np.arange(hist_len, hist_len + forecast_len)
        
        # GDP growth simulation
        historical = 2.5 + 0.8 * np.sin(2 * np.pi * t_hist / 12) + 0.3 * np.random.randn(hist_len)
        
        # Forecast with uncertainty
        forecast_mean = 2.5 + 0.8 * np.sin(2 * np.pi * t_forecast / 12)
        uncertainty = np.linspace(0.2, 0.8, forecast_len)
        
        q10 = forecast_mean - 1.28 * uncertainty
        q50 = forecast_mean
        q90 = forecast_mean + 1.28 * uncertainty
        
        fig_forecast = go.Figure()
        
        # Historical
        fig_forecast.add_trace(go.Scatter(
            x=t_hist, y=historical,
            mode='lines', name='Historical',
            line=dict(color='#4facfe', width=2)
        ))
        
        # Uncertainty bands
        fig_forecast.add_trace(go.Scatter(
            x=np.concatenate([t_forecast, t_forecast[::-1]]),
            y=np.concatenate([q90, q10[::-1]]),
            fill='toself', fillcolor='rgba(102, 126, 234, 0.2)',
            line=dict(color='rgba(255,255,255,0)'),
            name='10%-90% Interval'
        ))
        
        # Median forecast
        fig_forecast.add_trace(go.Scatter(
            x=t_forecast, y=q50,
            mode='lines', name='Median Forecast',
            line=dict(color='#667eea', width=2, dash='dash')
        ))
        
        fig_forecast.add_vline(x=hist_len, line_dash="dot", line_color="gray",
                               annotation_text="Forecast Start")
        
        fig_forecast.update_layout(
            title="TFT: Multi-Horizon Quantile Forecast",
            xaxis_title="Time Period",
            yaxis_title="GDP Growth (%)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#f0f9ff',
            height=400
        )
        
        st.plotly_chart(fig_forecast, use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Variable Importance Over Forecast Horizon")
        
        # Variable importance changing over horizon
        horizons = ['1 Day', '1 Week', '2 Weeks', '1 Month', '3 Months']
        
        importance_data = {
            'Recent History': [0.45, 0.35, 0.25, 0.15, 0.08],
            'Seasonal Pattern': [0.20, 0.25, 0.30, 0.35, 0.40],
            'External Factors': [0.15, 0.18, 0.22, 0.25, 0.28],
            'Trend': [0.10, 0.12, 0.13, 0.15, 0.14],
            'Static Features': [0.10, 0.10, 0.10, 0.10, 0.10]
        }
        
        fig_horizon = go.Figure()
        
        colors = ['#4facfe', '#f59e0b', '#10b981', '#ef4444', '#8b5cf6']
        
        for i, (var, values) in enumerate(importance_data.items()):
            fig_horizon.add_trace(go.Scatter(
                x=horizons, y=values,
                mode='lines+markers',
                name=var,
                line=dict(color=colors[i], width=2),
                marker=dict(size=8)
            ))
        
        fig_horizon.update_layout(
            title="Attention Shifts Across Forecast Horizons",
            xaxis_title="Forecast Horizon",
            yaxis_title="Attention Weight",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fef3c7',
            height=400,
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        
        st.plotly_chart(fig_horizon, use_container_width=True)
    
    # Application case study
    st.markdown("### 🏦 Case Study: Macro Forecasting / دراسة حالة: التنبؤ الكلي")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="advantage-card">
            <h4>🎯 Model Setup / إعداد النموذج</h4>
            <ul class="english-text">
                <li><strong>Target:</strong> Quarterly GDP growth</li>
                <li><strong>Static:</strong> Country, Development level</li>
                <li><strong>Known future:</strong> Calendar effects, holidays</li>
                <li><strong>Unknown future:</strong> Inflation, interest rates, oil prices</li>
                <li><strong>Horizon:</strong> 1-4 quarters ahead</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="advantage-card arabic-text">
            <h4>🎯 إعداد النموذج</h4>
            <ul>
                <li><strong>الهدف:</strong> نمو الناتج المحلي ربع السنوي</li>
                <li><strong>ثابتة:</strong> البلد، مستوى التنمية</li>
                <li><strong>معروفة مستقبلاً:</strong> تأثيرات التقويم، العطلات</li>
                <li><strong>غير معروفة مستقبلاً:</strong> التضخم، أسعار الفائدة، أسعار النفط</li>
                <li><strong>الأفق:</strong> 1-4 أرباع للأمام</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Performance comparison
    st.markdown("### 📊 Performance vs Traditional Methods")
    
    methods = ['ARIMA', 'VAR', 'Random Forest', 'LSTM', 'TFT']
    rmse = [1.2, 1.1, 0.95, 0.85, 0.72]
    interpretability = [0.9, 0.85, 0.4, 0.2, 0.8]
    
    fig_perf = make_subplots(rows=1, cols=2, 
                              subplot_titles=('Forecast Accuracy (Lower = Better)', 
                                            'Interpretability (Higher = Better)'))
    
    fig_perf.add_trace(
        go.Bar(x=methods, y=rmse, marker_color=['#94a3b8', '#94a3b8', '#94a3b8', '#94a3b8', '#4facfe'],
               text=[f'{r:.2f}' for r in rmse], textposition='outside'),
        row=1, col=1
    )
    
    fig_perf.add_trace(
        go.Bar(x=methods, y=interpretability, 
               marker_color=['#94a3b8', '#94a3b8', '#94a3b8', '#94a3b8', '#4facfe'],
               text=[f'{i:.0%}' for i in interpretability], textposition='outside'),
        row=1, col=2
    )
    
    fig_perf.update_layout(
        height=350,
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False
    )
    
    fig_perf.update_yaxes(title_text="RMSE", row=1, col=1)
    fig_perf.update_yaxes(title_text="Score", row=1, col=2)
    
    st.plotly_chart(fig_perf, use_container_width=True)

# Key Takeaways
st.markdown("---")
st.markdown("## 🎯 Key Takeaways / النقاط الرئيسية")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="transformer-card">
        <h4>English Summary</h4>
        <ol>
            <li><strong>Self-attention</strong> learns which time steps matter for prediction</li>
            <li><strong>Multi-head attention</strong> captures different temporal patterns</li>
            <li><strong>TFT</strong> provides state-of-the-art accuracy with built-in interpretability</li>
            <li><strong>Variable selection networks</strong> show feature importance directly</li>
            <li><strong>Caution:</strong> Attention weights ≠ ground truth importance</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="transformer-card arabic-text">
        <h4>ملخص بالعربية</h4>
        <ol>
            <li><strong>الانتباه الذاتي</strong> يتعلم أي الخطوات الزمنية مهمة للتنبؤ</li>
            <li><strong>الانتباه متعدد الرؤوس</strong> يلتقط أنماطاً زمنية مختلفة</li>
            <li><strong>TFT</strong> يوفر دقة متقدمة مع قابلية تفسير مدمجة</li>
            <li><strong>شبكات اختيار المتغيرات</strong> تُظهر أهمية المتغيرات مباشرة</li>
            <li><strong>تحذير:</strong> أوزان الانتباه ≠ الأهمية الحقيقية</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
            border-radius: 10px; color: white;">
    <p style="margin: 0;">📚 Prepared by <strong>Dr. Merwan Roudan</strong> | من إعداد <strong>د. مروان رودان</strong></p>
    <p style="margin: 0.5rem 0 0 0; opacity: 0.9; font-size: 0.9rem;">
        XAI for Economics: Comprehensive Guide | الذكاء الاصطناعي القابل للتفسير في الاقتصاد: دليل شامل
    </p>
</div>
""", unsafe_allow_html=True)
