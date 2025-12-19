import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Counterfactuals & Policy Simulation",
    page_icon="🔄",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@400;500;600;700&display=swap');

.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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

.concept-card {
    background: linear-gradient(135deg, #fff5f5 0%, #fef2f2 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #f56565;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.irf-card {
    background: linear-gradient(135deg, #f0fff4 0%, #e6fffa 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #48bb78;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.comparison-card {
    background: linear-gradient(135deg, #ebf8ff 0%, #e6fffa 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #4299e1;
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
    background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #f59e0b;
    margin: 1rem 0;
}

.application-box {
    background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #ec4899;
    margin: 1rem 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
    border-radius: 8px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1 style="margin:0; font-size: 2.5rem;">🔄 Counterfactual Analysis & Policy Simulation</h1>
    <h2 class="arabic-text" style="margin:0.5rem 0;">التحليل المضاد للواقع ومحاكاة السياسات</h2>
    <p style="margin-top: 1rem; opacity: 0.9;">What Would Have Happened If...?</p>
</div>
""", unsafe_allow_html=True)

# Introduction
st.markdown("""
<div class="concept-card">
    <h3>🎯 The Core Question of Economics / السؤال الجوهري في الاقتصاد</h3>
    <p class="english-text">
        <strong>Counterfactuals</strong> — "What would have happened to Y if X had been different?" — 
        are the foundation of economic reasoning and policy evaluation.
    </p>
    <p class="arabic-text">
        <strong>التحليل المضاد للواقع</strong> — "ماذا كان سيحدث لـ Y لو كان X مختلفاً؟" — 
        هو أساس التفكير الاقتصادي وتقييم السياسات.
    </p>
</div>
""", unsafe_allow_html=True)

# Tabs for different sections
tab1, tab2, tab3, tab4 = st.tabs([
    "📖 Concept | المفهوم",
    "📊 IRF Comparison | مقارنة دوال الاستجابة",
    "⚠️ Challenges | التحديات",
    "🏛️ Policy Applications | تطبيقات السياسات"
])

with tab1:
    st.markdown("## 💡 What are Counterfactuals? / ما هو التحليل المضاد للواقع؟")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="concept-card">
            <h4>📌 Definition / التعريف</h4>
            <p class="english-text">
                In Machine Learning, <strong>counterfactual explanations</strong> seek the 
                <em>minimal change</em> in inputs required to alter a prediction.
            </p>
            <p class="arabic-text">
                في التعلم الآلي، تبحث <strong>التفسيرات المضادة للواقع</strong> عن 
                <em>أقل تغيير</em> في المدخلات المطلوب لتغيير التنبؤ.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Example
        st.markdown("""
        <div class="irf-card">
            <h4>💳 Credit Example / مثال القرض</h4>
            <p class="english-text">
                "If your income were <strong>$5,000 higher</strong>, your loan would be <strong>approved</strong>."
            </p>
            <p class="arabic-text">
                "لو كان دخلك <strong>أعلى بـ 5000 دولار</strong>، لكان قرضك <strong>موافقاً عليه</strong>."
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Counterfactual visualization
        fig = go.Figure()
        
        # Original scenario
        x_orig = np.array([50000])
        y_orig = np.array([0.35])  # Probability of approval
        
        # Counterfactual scenario
        x_cf = np.array([55000])
        y_cf = np.array([0.65])
        
        # Decision boundary
        fig.add_shape(type="line", x0=52000, x1=52000, y0=0, y1=1,
                      line=dict(color="#f56565", width=3, dash="dash"))
        
        # Add regions
        fig.add_vrect(x0=40000, x1=52000, fillcolor="#fed7d7", opacity=0.3,
                      annotation_text="Rejected", annotation_position="top left")
        fig.add_vrect(x0=52000, x1=70000, fillcolor="#c6f6d5", opacity=0.3,
                      annotation_text="Approved", annotation_position="top right")
        
        # Original point
        fig.add_trace(go.Scatter(
            x=x_orig, y=y_orig,
            mode='markers+text',
            marker=dict(size=25, color='#e53e3e', symbol='x'),
            text=['Original'],
            textposition='bottom center',
            name='Original (Rejected)'
        ))
        
        # Counterfactual point
        fig.add_trace(go.Scatter(
            x=x_cf, y=y_cf,
            mode='markers+text',
            marker=dict(size=25, color='#38a169', symbol='star'),
            text=['Counterfactual'],
            textposition='top center',
            name='Counterfactual (Approved)'
        ))
        
        # Arrow
        fig.add_annotation(
            x=55000, y=0.65, ax=50000, ay=0.35,
            xref="x", yref="y", axref="x", ayref="y",
            showarrow=True, arrowhead=2, arrowsize=1.5,
            arrowwidth=2, arrowcolor="#667eea"
        )
        
        fig.update_layout(
            title="Counterfactual Explanation: Loan Approval",
            xaxis_title="Annual Income ($)",
            yaxis_title="Approval Probability",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fafafa',
            height=400,
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Mathematical formulation
    st.markdown("### 📐 Mathematical Formulation / الصياغة الرياضية")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="formula-box">
            <h4>Counterfactual Objective Function</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        x^{CF} = \arg\min_{x'} \left[ d(x, x') + \lambda \cdot \mathcal{L}(f(x'), y_{target}) \right]
        """)
        
        st.markdown("""
        **Where:**
        - $x^{CF}$: Counterfactual instance
        - $d(x, x')$: Distance between original and counterfactual
        - $\mathcal{L}$: Loss function for target prediction
        - $\lambda$: Trade-off parameter
        """)
    
    with col2:
        st.markdown("""
        <div class="formula-box">
            <h4 class="arabic-text">دالة الهدف المضادة للواقع</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="arabic-text">
        <p><strong>حيث:</strong></p>
        <ul style="direction: rtl;">
            <li>$x^{CF}$: المثال المضاد للواقع</li>
            <li>$d(x, x')$: المسافة بين الأصلي والمضاد</li>
            <li>$\mathcal{L}$: دالة الخسارة للتنبؤ المستهدف</li>
            <li>$\lambda$: معامل المفاضلة</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown("## 📊 Comparison with Impulse-Response Functions / مقارنة مع دوال الاستجابة للصدمات")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="irf-card">
            <h4>📈 Traditional IRF (SVAR) / دوال الاستجابة التقليدية</h4>
            <p class="english-text">
                In <strong>Structural VAR</strong> models, Impulse-Response Functions trace 
                variable trajectories after an exogenous shock.
            </p>
            <p class="arabic-text">
                في نماذج <strong>VAR الهيكلية</strong>، تتبع دوال الاستجابة للصدمات 
                مسارات المتغيرات بعد صدمة خارجية.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # IRF simulation
        np.random.seed(42)
        t = np.arange(0, 24)
        
        # Simple IRF decay
        irf_gdp = 0.8 * np.exp(-0.15 * t) * np.cos(0.3 * t)
        irf_inflation = 0.5 * np.exp(-0.1 * t) * np.sin(0.4 * t)
        irf_unemployment = -0.6 * np.exp(-0.12 * t) * (1 - np.exp(-0.3 * t))
        
        fig_irf = go.Figure()
        
        fig_irf.add_trace(go.Scatter(
            x=t, y=irf_gdp,
            mode='lines',
            name='GDP Response',
            line=dict(color='#4299e1', width=3)
        ))
        
        fig_irf.add_trace(go.Scatter(
            x=t, y=irf_inflation,
            mode='lines',
            name='Inflation Response',
            line=dict(color='#ed8936', width=3)
        ))
        
        fig_irf.add_trace(go.Scatter(
            x=t, y=irf_unemployment,
            mode='lines',
            name='Unemployment Response',
            line=dict(color='#e53e3e', width=3)
        ))
        
        fig_irf.add_hline(y=0, line_dash="dash", line_color="gray")
        
        fig_irf.update_layout(
            title="IRF: Response to Monetary Policy Shock",
            xaxis_title="Months After Shock",
            yaxis_title="Response (%)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#f0fff4',
            height=350
        )
        
        st.plotly_chart(fig_irf, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div class="comparison-card">
            <h4>🤖 ML Counterfactuals / التحليل المضاد بالتعلم الآلي</h4>
            <p class="english-text">
                ML-based counterfactuals offer a more <strong>flexible and nonlinear</strong> 
                alternative but lack SVAR's structural guarantees.
            </p>
            <p class="arabic-text">
                يوفر التحليل المضاد المبني على التعلم الآلي بديلاً <strong>أكثر مرونة ولا خطية</strong> 
                لكنه يفتقر للضمانات الهيكلية لـ SVAR.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # ML counterfactual - nonlinear response
        ml_response = 0.9 * np.exp(-0.08 * t) * (1 + 0.3 * np.sin(0.5 * t)) - 0.15
        ml_upper = ml_response + 0.2 * np.exp(-0.05 * t)
        ml_lower = ml_response - 0.2 * np.exp(-0.05 * t)
        
        fig_ml = go.Figure()
        
        fig_ml.add_trace(go.Scatter(
            x=np.concatenate([t, t[::-1]]),
            y=np.concatenate([ml_upper, ml_lower[::-1]]),
            fill='toself',
            fillcolor='rgba(102, 126, 234, 0.2)',
            line=dict(color='rgba(255,255,255,0)'),
            name='Uncertainty Band'
        ))
        
        fig_ml.add_trace(go.Scatter(
            x=t, y=ml_response,
            mode='lines',
            name='ML Counterfactual',
            line=dict(color='#667eea', width=3)
        ))
        
        fig_ml.add_hline(y=0, line_dash="dash", line_color="gray")
        
        fig_ml.update_layout(
            title="ML Counterfactual: Nonlinear Response Path",
            xaxis_title="Months After Intervention",
            yaxis_title="Effect Size",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#ebf8ff',
            height=350
        )
        
        st.plotly_chart(fig_ml, use_container_width=True)
    
    # Comparison table
    st.markdown("### 📋 Key Differences / الفروقات الرئيسية")
    
    comparison_data = {
        'Aspect': ['Structure', 'Flexibility', 'Guarantees', 'Nonlinearity', 'Uncertainty'],
        'الجانب': ['الهيكلية', 'المرونة', 'الضمانات', 'اللاخطية', 'عدم اليقين'],
        'Traditional IRF': ['Fixed linear', 'Limited', 'Strong (theory-based)', 'Limited', 'Confidence intervals'],
        'ML Counterfactuals': ['Flexible', 'High', 'Weaker', 'Full support', 'Needs bootstrap']
    }
    
    df_comparison = pd.DataFrame(comparison_data)
    
    fig_table = go.Figure(data=[go.Table(
        header=dict(
            values=['<b>Aspect</b>', '<b>الجانب</b>', '<b>Traditional IRF</b>', '<b>ML Counterfactuals</b>'],
            fill_color='#667eea',
            font=dict(color='white', size=14),
            align=['center', 'center', 'center', 'center']
        ),
        cells=dict(
            values=[df_comparison[col] for col in df_comparison.columns],
            fill_color=[['#f7fafc', '#edf2f7'] * 3],
            align=['center', 'center', 'left', 'left'],
            font=dict(size=12),
            height=30
        )
    )])
    
    fig_table.update_layout(height=250)
    st.plotly_chart(fig_table, use_container_width=True)

with tab3:
    st.markdown("## ⚠️ Challenges: Adversarial Examples / التحديات: الأمثلة العدائية")
    
    st.markdown("""
    <div class="warning-box">
        <h4>🚨 The Risk of Unrealistic Counterfactuals / خطر السيناريوهات غير الواقعية</h4>
        <p class="english-text">
            A risk with pure ML counterfactuals is generating <strong>"adversarial examples"</strong> 
            that are mathematically valid to fool the model but <em>economically absurd</em>.
        </p>
        <p class="arabic-text">
            خطر التحليل المضاد النقي بالتعلم الآلي هو توليد <strong>"أمثلة عدائية"</strong> 
            صالحة رياضياً لخداع النموذج لكنها <em>سخيفة اقتصادياً</em>.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ❌ Absurd Counterfactual Example")
        
        st.markdown("""
        <div class="concept-card">
            <p class="english-text" style="font-size: 1.1rem;">
                <strong>Scenario:</strong> "Sustained high inflation with zero interest rates 
                and zero unemployment"
            </p>
            <p class="arabic-text" style="font-size: 1.1rem;">
                <strong>سيناريو:</strong> "تضخم مرتفع مستدام مع معدلات فائدة صفرية 
                وبطالة صفرية"
            </p>
            <hr>
            <p>❌ <strong>Problem:</strong> Violates Phillips Curve and Taylor Rule!</p>
            <p class="arabic-text">❌ <strong>المشكلة:</strong> ينتهك منحنى فيليبس وقاعدة تايلور!</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Visualize impossible region
        fig_impossible = go.Figure()
        
        # Phillips curve approximation
        unemployment = np.linspace(2, 10, 50)
        inflation_phillips = 8 - 0.8 * unemployment + 0.5 * np.random.randn(50)
        
        fig_impossible.add_trace(go.Scatter(
            x=unemployment, y=inflation_phillips,
            mode='markers',
            marker=dict(size=8, color='#4299e1', opacity=0.6),
            name='Historical Data'
        ))
        
        # Impossible point
        fig_impossible.add_trace(go.Scatter(
            x=[0.5], y=[8],
            mode='markers+text',
            marker=dict(size=20, color='#e53e3e', symbol='x'),
            text=['Impossible!'],
            textposition='top right',
            name='Adversarial Counterfactual'
        ))
        
        # Add forbidden region
        fig_impossible.add_shape(
            type="rect", x0=0, x1=2, y0=6, y1=10,
            fillcolor="rgba(229, 62, 62, 0.2)",
            line=dict(color="red", dash="dash")
        )
        
        fig_impossible.update_layout(
            title="Phillips Curve with Impossible Region",
            xaxis_title="Unemployment Rate (%)",
            yaxis_title="Inflation Rate (%)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fff5f5',
            height=350
        )
        
        st.plotly_chart(fig_impossible, use_container_width=True)
    
    with col2:
        st.markdown("### ✅ Constrained Counterfactuals / التحليل المقيد")
        
        st.markdown("""
        <div class="irf-card">
            <h4>Solution: Manifold-Constrained Counterfactuals</h4>
            <p class="english-text">
                Recent research emphasizes using <strong>"impulse-constrained"</strong> or 
                <strong>manifold-constrained</strong> counterfactuals.
            </p>
            <p class="arabic-text">
                تؤكد الأبحاث الحديثة على استخدام التحليل المضاد <strong>"المقيد بالصدمات"</strong> 
                أو <strong>المقيد بالمتعدد</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        x^{CF} = \arg\min_{x' \in \mathcal{M}} \left[ d(x, x') + \lambda \cdot \mathcal{L}(f(x'), y_{target}) \right]
        """)
        
        st.markdown("""
        **Key Constraint Types:**
        
        | Type | Description | Example |
        |------|-------------|---------|
        | **Historical** | Stay within observed data range | Inflation ∈ [−2%, 15%] |
        | **Structural** | Respect economic relationships | Phillips Curve |
        | **Temporal** | Maintain time consistency | No jumps > 2σ |
        | **Causal** | Follow causal graph | Cause → Effect order |
        """)
        
        st.markdown("""
        <div class="arabic-text">
        <p><strong>أنواع القيود الرئيسية:</strong></p>
        <ul>
            <li><strong>تاريخية:</strong> البقاء ضمن نطاق البيانات المرصودة</li>
            <li><strong>هيكلية:</strong> احترام العلاقات الاقتصادية</li>
            <li><strong>زمنية:</strong> الحفاظ على الاتساق الزمني</li>
            <li><strong>سببية:</strong> اتباع الرسم البياني السببي</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

with tab4:
    st.markdown("## 🏛️ Policy Evaluation Applications / تطبيقات تقييم السياسات")
    
    st.markdown("""
    <div class="application-box">
        <h4>🎯 Rubin's Potential Outcomes Framework / إطار النتائج المحتملة لروبين</h4>
        <p class="english-text">
            Counterfactuals are essential for assessing the impact of regulatory interventions, 
            aligning with <strong>Rubin's potential outcomes framework</strong> widely used in microeconometrics.
        </p>
        <p class="arabic-text">
            التحليل المضاد للواقع أساسي لتقييم تأثير التدخلات التنظيمية، 
            بما يتوافق مع <strong>إطار روبين للنتائج المحتملة</strong> المستخدم على نطاق واسع في الاقتصاد الجزئي القياسي.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Treatment effect formula
    st.markdown("### 📐 Causal Treatment Effect / تأثير العلاج السببي")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="formula-box">
            <h4>Average Treatment Effect (ATE)</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.latex(r"""
        \tau_{ATE} = E[Y^{(1)} - Y^{(0)}]
        """)
        
        st.latex(r"""
        \text{Where: } Y^{(1)} = \text{Outcome with treatment}
        """)
        st.latex(r"""
        Y^{(0)} = \text{Outcome without treatment}
        """)
    
    with col2:
        st.markdown("""
        <div class="formula-box">
            <h4 class="arabic-text">متوسط تأثير العلاج</h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="arabic-text">
        <p><strong>حيث:</strong></p>
        <ul>
            <li>$Y^{(1)}$: النتيجة مع العلاج/التدخل</li>
            <li>$Y^{(0)}$: النتيجة بدون العلاج/التدخل</li>
            <li>$\\tau_{ATE}$: متوسط تأثير العلاج</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Banking regulation example
    st.markdown("### 🏦 Example: Capital Regulation Impact / مثال: تأثير تنظيم رأس المال")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Simulate bank default probabilities
        np.random.seed(42)
        n_banks = 50
        
        # Without regulation
        default_no_reg = np.random.beta(3, 5, n_banks) * 0.3
        
        # With regulation (lower default probability)
        default_with_reg = default_no_reg * 0.6 + np.random.normal(0, 0.02, n_banks)
        default_with_reg = np.clip(default_with_reg, 0, 1)
        
        fig_banks = go.Figure()
        
        fig_banks.add_trace(go.Scatter(
            x=default_no_reg * 100,
            y=default_with_reg * 100,
            mode='markers',
            marker=dict(
                size=12,
                color=default_no_reg - default_with_reg,
                colorscale='RdYlGn',
                showscale=True,
                colorbar=dict(title='Effect')
            ),
            text=[f'Bank {i+1}' for i in range(n_banks)],
            hovertemplate='Bank %{text}<br>Without Reg: %{x:.1f}%<br>With Reg: %{y:.1f}%'
        ))
        
        # 45-degree line
        fig_banks.add_trace(go.Scatter(
            x=[0, 30], y=[0, 30],
            mode='lines',
            line=dict(dash='dash', color='gray'),
            name='No Effect Line'
        ))
        
        fig_banks.update_layout(
            title="Counterfactual: Default Probability",
            xaxis_title="P(Default) without Regulation (%)",
            yaxis_title="P(Default) with Regulation (%)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fdf2f8',
            height=400
        )
        
        st.plotly_chart(fig_banks, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div class="irf-card">
            <h4>📊 Interpretation / التفسير</h4>
            <p class="english-text">
                Points <strong>below</strong> the diagonal line indicate banks where 
                regulation <em>reduced</em> default probability.
            </p>
            <p class="arabic-text">
                النقاط <strong>أسفل</strong> الخط القطري تشير إلى البنوك التي 
                <em>خفض</em> فيها التنظيم احتمالية التعثر.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Summary statistics
        ate = np.mean(default_no_reg - default_with_reg) * 100
        ate_std = np.std(default_no_reg - default_with_reg) * 100
        
        st.markdown(f"""
        <div class="formula-box">
            <h4>Treatment Effect Results</h4>
            <p><strong>ATE = {ate:.2f}%</strong> (SE: {ate_std:.2f}%)</p>
            <p>Regulation reduces default probability by ~{ate:.1f} percentage points on average</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="arabic-text">
        <p><strong>النتيجة:</strong> التنظيم يخفض احتمالية التعثر بنحو {:.1f} نقطة مئوية في المتوسط</p>
        </div>
        """.format(ate), unsafe_allow_html=True)

# Key Takeaways
st.markdown("---")
st.markdown("## 🎯 Key Takeaways / النقاط الرئيسية")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="concept-card">
        <h4>English Summary</h4>
        <ol>
            <li><strong>Counterfactuals</strong> answer "what if?" questions essential for policy</li>
            <li><strong>ML counterfactuals</strong> are more flexible than traditional IRFs but need constraints</li>
            <li><strong>Adversarial examples</strong> can be economically absurd</li>
            <li><strong>Manifold-constrained</strong> counterfactuals bridge ML flexibility with economic theory</li>
            <li><strong>Treatment effects</strong> quantify causal policy impacts</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="concept-card arabic-text">
        <h4>ملخص بالعربية</h4>
        <ol>
            <li><strong>التحليل المضاد للواقع</strong> يجيب على أسئلة "ماذا لو؟" الأساسية للسياسات</li>
            <li><strong>التحليل المضاد بالتعلم الآلي</strong> أكثر مرونة من IRFs التقليدية لكنه يحتاج قيوداً</li>
            <li><strong>الأمثلة العدائية</strong> قد تكون سخيفة اقتصادياً</li>
            <li><strong>التحليل المقيد بالمتعدد</strong> يجمع بين مرونة ML والنظرية الاقتصادية</li>
            <li><strong>تأثيرات العلاج</strong> تقيس التأثيرات السببية للسياسات</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 10px; color: white;">
    <p style="margin: 0;">📚 Prepared by <strong>Dr. Merwan Roudan</strong> | من إعداد <strong>د. مروان رودان</strong></p>
    <p style="margin: 0.5rem 0 0 0; opacity: 0.9; font-size: 0.9rem;">
        XAI for Economics: Comprehensive Guide | الذكاء الاصطناعي القابل للتفسير في الاقتصاد: دليل شامل
    </p>
</div>
""", unsafe_allow_html=True)
