import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Regime Detection & Structural Changes",
    page_icon="📉",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@400;500;600;700&display=swap');

.main-header {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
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

.regime-card {
    background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #f59e0b;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.expansion-card {
    background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #10b981;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.recession-card {
    background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #ef4444;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.anchor-card {
    background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #6366f1;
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

.insight-box {
    background: linear-gradient(135deg, #ecfeff 0%, #cffafe 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #06b6d4;
    margin: 1rem 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: linear-gradient(135deg, #fce7f3 0%, #fbcfe8 100%);
    border-radius: 8px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1 style="margin:0; font-size: 2.5rem;">📉 Regime Detection & Structural Changes</h1>
    <h2 class="arabic-text" style="margin:0.5rem 0;">كشف الأنظمة والتغييرات الهيكلية</h2>
    <p style="margin-top: 1rem; opacity: 0.9;">Using XAI to Detect When Economic Rules Change</p>
</div>
""", unsafe_allow_html=True)

# Introduction
st.markdown("""
<div class="regime-card">
    <h3>📊 Non-Stationarity in Economics / عدم الاستقرارية في الاقتصاد</h3>
    <p class="english-text">
        Economic time series are <strong>rarely stationary</strong>; they are subject to 
        <strong>regime changes</strong> (e.g., expansion vs. recession, pre- vs. post-COVID).
    </p>
    <p class="arabic-text">
        السلاسل الزمنية الاقتصادية <strong>نادراً ما تكون مستقرة</strong>؛ فهي عرضة 
        <strong>لتغييرات النظام</strong> (مثل التوسع مقابل الركود، ما قبل وما بعد كوفيد).
    </p>
</div>
""", unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 The Problem | المشكلة",
    "📊 XAI as Time Series | XAI كسلسلة زمنية",
    "🎯 Anchors & Rules | القواعد والمراسي",
    "🔬 Anomaly Detection | كشف الشذوذ"
])

with tab1:
    st.markdown("## ⚠️ The Single Global Score Problem / مشكلة الدرجة العالمية الواحدة")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="recession-card">
            <h4>❌ The Limitation / القيد</h4>
            <p class="english-text">
                An XAI method providing a <strong>single global importance score</strong> 
                for "Volatility" can be <em>misleading</em> if volatility is predictive 
                only during crises but is noise during stability.
            </p>
            <p class="arabic-text">
                طريقة XAI التي توفر <strong>درجة أهمية عالمية واحدة</strong> 
                لـ "التقلب" يمكن أن تكون <em>مضللة</em> إذا كان التقلب تنبؤياً 
                فقط خلال الأزمات لكنه ضوضاء خلال الاستقرار.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="expansion-card">
            <h4>✅ The Solution / الحل</h4>
            <p class="english-text">
                Track XAI outputs <strong>over time</strong> to detect when 
                feature importance <em>shifts significantly</em>.
            </p>
            <p class="arabic-text">
                تتبع مخرجات XAI <strong>عبر الزمن</strong> للكشف عن 
                التحول الكبير في <em>أهمية المتغيرات</em>.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Simulate regime-dependent importance
        np.random.seed(42)
        n_periods = 200
        
        # Define regimes
        regime = np.zeros(n_periods)
        regime[50:80] = 1  # Crisis 1
        regime[140:170] = 1  # Crisis 2
        
        # Feature importance changes with regime
        volatility_importance = np.where(regime == 1, 
                                         0.7 + 0.1 * np.random.randn(n_periods),
                                         0.2 + 0.1 * np.random.randn(n_periods))
        gdp_importance = np.where(regime == 1,
                                  0.15 + 0.05 * np.random.randn(n_periods),
                                  0.5 + 0.1 * np.random.randn(n_periods))
        
        fig = go.Figure()
        
        # Add crisis regions
        fig.add_vrect(x0=50, x1=80, fillcolor="rgba(239, 68, 68, 0.2)", 
                      layer="below", line_width=0, annotation_text="Crisis 1")
        fig.add_vrect(x0=140, x1=170, fillcolor="rgba(239, 68, 68, 0.2)", 
                      layer="below", line_width=0, annotation_text="Crisis 2")
        
        fig.add_trace(go.Scatter(
            x=list(range(n_periods)), y=volatility_importance,
            mode='lines', name='Volatility Importance',
            line=dict(color='#ef4444', width=2)
        ))
        
        fig.add_trace(go.Scatter(
            x=list(range(n_periods)), y=gdp_importance,
            mode='lines', name='GDP Importance',
            line=dict(color='#10b981', width=2)
        ))
        
        fig.update_layout(
            title="Feature Importance Changes Across Regimes",
            xaxis_title="Time Period",
            yaxis_title="SHAP Importance",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fefce8',
            height=400,
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Global vs Time-varying comparison
    st.markdown("### 📊 Global vs Time-Varying Importance / الأهمية العالمية مقابل المتغيرة")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Global average (misleading)
        avg_vol = np.mean(volatility_importance)
        avg_gdp = np.mean(gdp_importance)
        
        fig_global = go.Figure(data=[
            go.Bar(name='Features', x=['Volatility', 'GDP'], y=[avg_vol, avg_gdp],
                   marker_color=['#ef4444', '#10b981'])
        ])
        
        fig_global.update_layout(
            title="❌ Global Average (Misleading)",
            yaxis_title="Average Importance",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fee2e2',
            height=300
        )
        
        st.plotly_chart(fig_global, use_container_width=True)
        
        st.markdown("""
        <p class="english-text" style="text-align: center;">
            Both features appear <em>equally important</em> on average
        </p>
        <p class="arabic-text">
            يبدو كلا المتغيرين <em>متساويين في الأهمية</em> في المتوسط
        </p>
        """, unsafe_allow_html=True)
    
    with col2:
        # Regime-specific (accurate)
        crisis_vol = np.mean(volatility_importance[regime == 1])
        crisis_gdp = np.mean(gdp_importance[regime == 1])
        normal_vol = np.mean(volatility_importance[regime == 0])
        normal_gdp = np.mean(gdp_importance[regime == 0])
        
        fig_regime = go.Figure(data=[
            go.Bar(name='Crisis', x=['Volatility', 'GDP'], y=[crisis_vol, crisis_gdp],
                   marker_color='#ef4444'),
            go.Bar(name='Normal', x=['Volatility', 'GDP'], y=[normal_vol, normal_gdp],
                   marker_color='#10b981')
        ])
        
        fig_regime.update_layout(
            title="✅ Regime-Specific (Accurate)",
            yaxis_title="Average Importance",
            barmode='group',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#d1fae5',
            height=300
        )
        
        st.plotly_chart(fig_regime, use_container_width=True)
        
        st.markdown("""
        <p class="english-text" style="text-align: center;">
            Clear pattern: Volatility dominates in crises, GDP in normal times
        </p>
        <p class="arabic-text">
            نمط واضح: التقلب يهيمن في الأزمات، الناتج المحلي في الأوقات العادية
        </p>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown("## 📈 Treating XAI Outputs as Time Series / معاملة مخرجات XAI كسلاسل زمنية")
    
    st.markdown("""
    <div class="insight-box">
        <h4>💡 Key Insight / الرؤية الرئيسية</h4>
        <p class="english-text">
            Sequences of SHAP values (or similar) are themselves <strong>time series</strong> 
            to which traditional econometric techniques can be applied.
        </p>
        <p class="arabic-text">
            تسلسلات قيم SHAP (أو ما شابهها) هي نفسها <strong>سلاسل زمنية</strong> 
            يمكن تطبيق التقنيات الاقتصادية القياسية التقليدية عليها.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="anchor-card">
            <h4>🔧 Applicable Techniques / التقنيات القابلة للتطبيق</h4>
            <ul class="english-text">
                <li><strong>Structural Break Tests:</strong> Chow test, CUSUM, Bai-Perron</li>
                <li><strong>Regime Switching:</strong> Markov-Switching models</li>
                <li><strong>Change Point Detection:</strong> PELT, Binary Segmentation</li>
                <li><strong>Rolling Statistics:</strong> Moving averages, rolling correlations</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="anchor-card arabic-text">
            <h4>🔧 التقنيات القابلة للتطبيق</h4>
            <ul>
                <li><strong>اختبارات الكسر الهيكلي:</strong> اختبار تشاو، CUSUM، باي-بيرون</li>
                <li><strong>تبديل الأنظمة:</strong> نماذج ماركوف للتبديل</li>
                <li><strong>كشف نقاط التغيير:</strong> PELT، التجزئة الثنائية</li>
                <li><strong>الإحصائيات المتدحرجة:</strong> المتوسطات المتحركة</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # CUSUM-like visualization
        np.random.seed(42)
        n = 200
        
        # Generate SHAP values with a structural break
        shap_series = np.cumsum(np.random.randn(n) * 0.1)
        shap_series[100:] += np.linspace(0, 2, 100)  # Add trend after break
        
        # CUSUM statistic
        mean_shap = np.mean(shap_series[:100])  # Pre-break mean
        cusum = np.cumsum(shap_series - mean_shap) / (np.std(shap_series[:100]) * np.sqrt(n))
        
        fig_cusum = make_subplots(rows=2, cols=1, 
                                   subplot_titles=('SHAP Values Over Time', 'CUSUM Statistic'))
        
        fig_cusum.add_trace(
            go.Scatter(x=list(range(n)), y=shap_series, 
                      mode='lines', name='SHAP Values',
                      line=dict(color='#6366f1', width=2)),
            row=1, col=1
        )
        
        fig_cusum.add_vline(x=100, line_dash="dash", line_color="red", row=1, col=1)
        
        fig_cusum.add_trace(
            go.Scatter(x=list(range(n)), y=cusum,
                      mode='lines', name='CUSUM',
                      line=dict(color='#f59e0b', width=2)),
            row=2, col=1
        )
        
        # Critical bounds
        critical = 1.36 * np.sqrt(np.arange(1, n+1) / n)
        fig_cusum.add_trace(
            go.Scatter(x=list(range(n)), y=critical,
                      mode='lines', name='Upper Bound',
                      line=dict(color='red', dash='dash')),
            row=2, col=1
        )
        fig_cusum.add_trace(
            go.Scatter(x=list(range(n)), y=-critical,
                      mode='lines', name='Lower Bound',
                      line=dict(color='red', dash='dash')),
            row=2, col=1
        )
        
        fig_cusum.update_layout(
            height=500,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#f5f3ff',
            showlegend=True
        )
        
        st.plotly_chart(fig_cusum, use_container_width=True)
    
    # Markov Switching illustration
    st.markdown("### 🔄 Markov-Switching Model for XAI / نموذج ماركوف للتبديل")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="formula-box">
            <h4>Markov-Switching SHAP Model</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        \phi_t^{(j)} = \mu_{S_t}^{(j)} + \epsilon_t^{(j)}
        """)
        
        st.latex(r"""
        P(S_t = k | S_{t-1} = l) = p_{lk}
        """)
        
        st.markdown("""
        **Where:**
        - $\phi_t^{(j)}$: SHAP value for feature $j$ at time $t$
        - $S_t$: Hidden regime state
        - $\mu_{S_t}^{(j)}$: Regime-dependent mean importance
        - $p_{lk}$: Transition probability from regime $l$ to $k$
        """)
    
    with col2:
        # Transition matrix visualization
        P = np.array([[0.95, 0.05], [0.10, 0.90]])
        
        fig_trans = go.Figure(data=go.Heatmap(
            z=P,
            x=['Stay Normal', 'Enter Crisis'],
            y=['From Normal', 'From Crisis'],
            text=[[f'{P[i,j]:.2f}' for j in range(2)] for i in range(2)],
            texttemplate='%{text}',
            colorscale='RdYlGn_r',
            showscale=True
        ))
        
        fig_trans.update_layout(
            title="Regime Transition Probabilities",
            height=300,
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_trans, use_container_width=True)
        
        st.markdown("""
        <div class="insight-box arabic-text">
            <p><strong>التفسير:</strong> احتمال 95% للبقاء في النظام العادي، 
            واحتمال 5% فقط للدخول في أزمة من الحالة العادية.</p>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.markdown("## ⚓ Anchors: Rule-Based XAI / المراسي: XAI القائم على القواعد")
    
    st.markdown("""
    <div class="anchor-card">
        <h4>🎯 What are Anchors? / ما هي المراسي؟</h4>
        <p class="english-text">
            <strong>Anchors</strong> are rule-based explanations that identify conditions 
            <em>sufficient</em> for a prediction, regardless of other features.
        </p>
        <p class="arabic-text">
            <strong>المراسي</strong> هي تفسيرات قائمة على القواعد تحدد الشروط 
            <em>الكافية</em> للتنبؤ، بغض النظر عن المتغيرات الأخرى.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📋 Anchor Example / مثال على المرساة")
        
        st.markdown("""
        <div class="expansion-card">
            <h4>🏦 Bank Default Prediction</h4>
            <p class="english-text">
                <strong>Anchor Rule:</strong><br>
                IF <code>Capital Ratio < 4%</code> AND <code>NPL Ratio > 8%</code><br>
                THEN <code>Prediction = High Risk</code><br>
                <em>Precision: 95%</em>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="expansion-card arabic-text">
            <h4>🏦 التنبؤ بتعثر البنوك</h4>
            <p>
                <strong>قاعدة المرساة:</strong><br>
                إذا كانت <code>نسبة رأس المال < 4%</code> و <code>نسبة القروض المتعثرة > 8%</code><br>
                فإن <code>التنبؤ = مخاطر عالية</code><br>
                <em>الدقة: 95%</em>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Mathematical definition
        st.markdown("""
        <div class="formula-box">
            <h4>Anchor Definition</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        A(x) = \text{anchor} \iff P(f(z) = f(x) | A \subseteq z) \geq \tau
        """)
        
        st.markdown("""
        **Where:**
        - $A$: Set of predicates (conditions)
        - $\tau$: Precision threshold (e.g., 95%)
        - $z$: Perturbed instances satisfying $A$
        """)
    
    with col2:
        # Visualization of anchor regions
        np.random.seed(42)
        n_points = 200
        
        capital = np.random.uniform(0, 15, n_points)
        npl = np.random.uniform(0, 15, n_points)
        
        # Classification based on rules
        high_risk = (capital < 4) & (npl > 8)
        medium_risk = ((capital < 6) & (npl > 5)) & ~high_risk
        low_risk = ~high_risk & ~medium_risk
        
        colors = np.where(high_risk, 'High Risk', 
                         np.where(medium_risk, 'Medium Risk', 'Low Risk'))
        
        fig_anchor = go.Figure()
        
        # Add anchor region
        fig_anchor.add_shape(
            type="rect", x0=0, x1=4, y0=8, y1=15,
            fillcolor="rgba(239, 68, 68, 0.3)",
            line=dict(color="red", width=2, dash="dash"),
            label=dict(text="Anchor Region")
        )
        
        for risk, color in [('High Risk', '#ef4444'), ('Medium Risk', '#f59e0b'), ('Low Risk', '#10b981')]:
            mask = colors == risk
            fig_anchor.add_trace(go.Scatter(
                x=capital[mask], y=npl[mask],
                mode='markers',
                name=risk,
                marker=dict(size=8, color=color, opacity=0.7)
            ))
        
        fig_anchor.update_layout(
            title="Anchor Region: High Risk Classification",
            xaxis_title="Capital Ratio (%)",
            yaxis_title="NPL Ratio (%)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#e0e7ff',
            height=400
        )
        
        st.plotly_chart(fig_anchor, use_container_width=True)
    
    # Regime-dependent anchors
    st.markdown("### 🔄 Regime-Dependent Anchors / المراسي المعتمدة على النظام")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="expansion-card">
            <h4>📈 Expansion Regime / نظام التوسع</h4>
            <p class="english-text">
                <strong>Anchor:</strong> IF <code>Debt/GDP < 60%</code><br>
                THEN <code>Sovereign Rating = Investment Grade</code>
            </p>
            <p class="arabic-text">
                <strong>المرساة:</strong> إذا <code>الدين/الناتج < 60%</code><br>
                فإن <code>التصنيف السيادي = درجة استثمارية</code>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="recession-card">
            <h4>📉 Recession Regime / نظام الركود</h4>
            <p class="english-text">
                <strong>Anchor:</strong> IF <code>Debt/GDP < 40%</code> AND <code>FX Reserves > 6 months</code><br>
                THEN <code>Sovereign Rating = Investment Grade</code>
            </p>
            <p class="arabic-text">
                <strong>المرساة:</strong> إذا <code>الدين/الناتج < 40%</code> و <code>احتياطي النقد > 6 أشهر</code><br>
                فإن <code>التصنيف السيادي = درجة استثمارية</code>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="insight-box">
        <h4>💡 Economic Insight / رؤية اقتصادية</h4>
        <p class="english-text">
            The same outcome requires <strong>stricter conditions</strong> during recessions, 
            reflecting increased risk sensitivity in crisis periods.
        </p>
        <p class="arabic-text">
            نفس النتيجة تتطلب <strong>شروطاً أكثر صرامة</strong> خلال فترات الركود، 
            مما يعكس زيادة الحساسية للمخاطر في فترات الأزمات.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab4:
    st.markdown("## 🔬 Anomaly Detection via XAI / كشف الشذوذ عبر XAI")
    
    st.markdown("""
    <div class="regime-card">
        <h4>🎯 XAI for Monitoring / XAI للمراقبة</h4>
        <p class="english-text">
            Tracking explanation patterns can reveal <strong>anomalies</strong> or 
            <strong>model drift</strong> before performance degradation becomes apparent.
        </p>
        <p class="arabic-text">
            تتبع أنماط التفسير يمكن أن يكشف <strong>الشذوذ</strong> أو 
            <strong>انجراف النموذج</strong> قبل أن يصبح تدهور الأداء واضحاً.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Monitoring Dashboard")
        
        # Simulate monitoring data
        np.random.seed(42)
        n_days = 100
        
        # Normal pattern with anomaly
        shap_volatility = 0.3 + 0.1 * np.random.randn(n_days)
        shap_volatility[70:75] = 0.8 + 0.05 * np.random.randn(5)  # Anomaly
        
        # Rolling mean and std
        window = 10
        rolling_mean = pd.Series(shap_volatility).rolling(window).mean()
        rolling_std = pd.Series(shap_volatility).rolling(window).std()
        
        upper_bound = rolling_mean + 2 * rolling_std
        lower_bound = rolling_mean - 2 * rolling_std
        
        fig_monitor = go.Figure()
        
        # Confidence bands
        fig_monitor.add_trace(go.Scatter(
            x=list(range(n_days)) + list(range(n_days))[::-1],
            y=list(upper_bound) + list(lower_bound)[::-1],
            fill='toself',
            fillcolor='rgba(99, 102, 241, 0.2)',
            line=dict(color='rgba(255,255,255,0)'),
            name='2σ Band'
        ))
        
        # Actual values
        fig_monitor.add_trace(go.Scatter(
            x=list(range(n_days)), y=shap_volatility,
            mode='lines+markers',
            name='SHAP(Volatility)',
            line=dict(color='#6366f1', width=2),
            marker=dict(size=4)
        ))
        
        # Highlight anomaly
        fig_monitor.add_vrect(x0=70, x1=75, fillcolor="rgba(239, 68, 68, 0.3)",
                             layer="below", line_width=0,
                             annotation_text="⚠️ Anomaly", annotation_position="top")
        
        fig_monitor.update_layout(
            title="SHAP Value Monitoring with Anomaly Detection",
            xaxis_title="Day",
            yaxis_title="SHAP Value",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#ecfeff',
            height=400
        )
        
        st.plotly_chart(fig_monitor, use_container_width=True)
    
    with col2:
        st.markdown("### 🚨 Alert System / نظام التنبيه")
        
        st.markdown("""
        <div class="recession-card">
            <h4>⚠️ Anomaly Detected!</h4>
            <p class="english-text">
                <strong>Date:</strong> Days 70-75<br>
                <strong>Feature:</strong> Volatility<br>
                <strong>Status:</strong> SHAP values exceeded 2σ threshold<br>
                <strong>Recommendation:</strong> Investigate potential regime shift
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="recession-card arabic-text">
            <h4>⚠️ تم اكتشاف شذوذ!</h4>
            <p>
                <strong>التاريخ:</strong> الأيام 70-75<br>
                <strong>المتغير:</strong> التقلب<br>
                <strong>الحالة:</strong> تجاوزت قيم SHAP عتبة 2σ<br>
                <strong>التوصية:</strong> التحقيق في تحول النظام المحتمل
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Alert types table
        st.markdown("### 📋 Alert Types / أنواع التنبيهات")
        
        alert_data = {
            'Alert Type': ['Level Shift', 'Variance Change', 'Correlation Break', 'Sign Reversal'],
            'نوع التنبيه': ['تحول المستوى', 'تغير التباين', 'كسر الارتباط', 'انعكاس الإشارة'],
            'Description': ['Mean SHAP changes significantly', 'SHAP volatility increases', 
                           'Feature interactions change', 'Feature effect changes sign'],
            'Severity': ['🟡 Medium', '🟠 High', '🔴 Critical', '🔴 Critical']
        }
        
        df_alerts = pd.DataFrame(alert_data)
        
        fig_alerts = go.Figure(data=[go.Table(
            header=dict(
                values=['<b>Alert Type</b>', '<b>نوع التنبيه</b>', '<b>Description</b>', '<b>Severity</b>'],
                fill_color='#6366f1',
                font=dict(color='white', size=12),
                align='center'
            ),
            cells=dict(
                values=[df_alerts[col] for col in df_alerts.columns],
                fill_color=[['#f5f3ff', '#ede9fe'] * 2],
                align='left',
                font=dict(size=11),
                height=30
            )
        )])
        
        fig_alerts.update_layout(height=200)
        st.plotly_chart(fig_alerts, use_container_width=True)

# Key Takeaways
st.markdown("---")
st.markdown("## 🎯 Key Takeaways / النقاط الرئيسية")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="anchor-card">
        <h4>English Summary</h4>
        <ol>
            <li><strong>Global scores mislead</strong> when feature importance varies across regimes</li>
            <li><strong>XAI outputs are time series</strong> amenable to econometric analysis</li>
            <li><strong>Structural break tests</strong> can detect regime changes in explanations</li>
            <li><strong>Anchors provide rules</strong> that may differ by economic regime</li>
            <li><strong>Monitoring XAI patterns</strong> enables early anomaly detection</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="anchor-card arabic-text">
        <h4>ملخص بالعربية</h4>
        <ol>
            <li><strong>الدرجات العالمية مضللة</strong> عندما تختلف أهمية المتغيرات عبر الأنظمة</li>
            <li><strong>مخرجات XAI سلاسل زمنية</strong> قابلة للتحليل الاقتصادي القياسي</li>
            <li><strong>اختبارات الكسر الهيكلي</strong> تكشف تغييرات النظام في التفسيرات</li>
            <li><strong>المراسي توفر قواعد</strong> قد تختلف حسب النظام الاقتصادي</li>
            <li><strong>مراقبة أنماط XAI</strong> تمكن من الكشف المبكر عن الشذوذ</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
            border-radius: 10px; color: white;">
    <p style="margin: 0;">📚 Prepared by <strong>Dr. Merwan Roudan</strong> | من إعداد <strong>د. مروان رودان</strong></p>
    <p style="margin: 0.5rem 0 0 0; opacity: 0.9; font-size: 0.9rem;">
        XAI for Economics: Comprehensive Guide | الذكاء الاصطناعي القابل للتفسير في الاقتصاد: دليل شامل
    </p>
</div>
""", unsafe_allow_html=True)
