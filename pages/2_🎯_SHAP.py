# -*- coding: utf-8 -*-
"""
Page 2: SHAP - SHapley Additive exPlanations
قيم شابلي
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="SHAP | قيم شابلي",
    page_icon="🎯",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .page-header {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }
    
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.08);
        margin: 1rem 0;
        border-left: 4px solid;
    }
    
    .card-purple { border-color: #667eea; background: linear-gradient(135deg, #fff 0%, #f3e8ff 100%); }
    .card-blue { border-color: #4facfe; background: linear-gradient(135deg, #fff 0%, #e8f4fd 100%); }
    .card-pink { border-color: #f093fb; background: linear-gradient(135deg, #fff 0%, #ffeef8 100%); }
    .card-mint { border-color: #00f2fe; background: linear-gradient(135deg, #fff 0%, #e8fff4 100%); }
    .card-peach { border-color: #f5576c; background: linear-gradient(135deg, #fff 0%, #fff5e8 100%); }
    
    .formula-box {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f4fd 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 2px solid #f093fb;
    }
    
    .term-box {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        margin: 0.2rem;
        font-size: 0.9rem;
    }
    
    .arabic-term {
        font-family: 'Tajawal', sans-serif;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    .axiom-box {
        background: linear-gradient(135deg, #e8fff4 0%, #e8f4fd 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 0.5rem 0;
        border-left: 5px solid #00f2fe;
    }
</style>
""", unsafe_allow_html=True)

# Page Header
st.markdown("""
<div class="page-header">
    <h1>🎯 SHAP - SHapley Additive exPlanations</h1>
    <h2>قيم شابلي التفسيرية المضافة</h2>
    <p>المعيار الذهبي في التفسير الاقتصادي | The Gold Standard in Economic Explainability</p>
</div>
""", unsafe_allow_html=True)

# Introduction
st.markdown("## 🎯 مقدمة | Introduction")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-pink">
        <h3>ما هو SHAP؟</h3>
        <p style="font-family: 'Tajawal', sans-serif; line-height: 1.8;">
        SHAP هو طريقة متقدمة للتفسير تعتمد على <strong>نظرية الألعاب التعاونية</strong>. تُسند لكل ميزة 
        قيمة أهمية بناءً على مساهمتها الهامشية في مخرجات النموذج، مُتوسطة على جميع تحالفات الميزات الممكنة.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>What is SHAP?</h3>
        <p style="line-height: 1.8;">
        SHAP is an advanced explainability method based on <strong>cooperative game theory</strong>. 
        It assigns each feature an importance value based on its marginal contribution to the model 
        output, averaged over all possible feature coalitions.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Lloyd Shapley Nobel Prize
st.markdown("""
<div class="info-card card-peach">
    <h4>🏆 جائزة نوبل | Nobel Prize</h4>
    <p>
    سُميت قيم شابلي تيمناً بـ <strong>Lloyd Shapley</strong> الذي قدم المفهوم عام 1953 
    وحصل على جائزة نوبل في الاقتصاد عام 2012 لأعماله في نظرية الألعاب التعاونية.
    </p>
</div>
""", unsafe_allow_html=True)

# Mathematical Foundation
st.markdown("---")
st.markdown("## 📐 الأساس الرياضي | Mathematical Foundation")

st.markdown("### صيغة شابلي | Shapley Value Formula")

st.markdown("""
<div class="formula-box">
    <h4>الصيغة العامة لقيمة شابلي | General Shapley Value Formula</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
\phi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|! \cdot (n - |S| - 1)!}{n!} \left[ v(S \cup \{i\}) - v(S) \right]
''')

st.markdown("""
حيث:
- $φ_i(v)$ : قيمة شابلي للميزة $i$
- $N$ : مجموعة جميع الميزات
- $S$ : تحالف (مجموعة جزئية) من الميزات لا تحتوي $i$
- $n$ : العدد الإجمالي للميزات
- $v(S)$ : دالة القيمة - عادةً $E[f(x)|x_S]$ (التوقع الشرطي)
- $v(S ∪ {i}) - v(S)$ : المساهمة الهامشية للميزة $i$ عند الانضمام للتحالف $S$

Where:
- $φ_i(v)$ : Shapley value for feature $i$
- $N$ : Set of all features
- $S$ : Coalition (subset) of features not containing $i$
- $n$ : Total number of features
- $v(S)$ : Value function - typically $E[f(x)|x_S]$ (conditional expectation)
- $v(S ∪ {i}) - v(S)$ : Marginal contribution of feature $i$ when joining coalition $S$
""")

# Interactive Shapley Calculation Example
st.markdown("### 🎮 مثال تفاعلي | Interactive Example")

st.markdown("""
<div class="info-card card-mint">
    <h4>🏠 مثال: التنبؤ بأسعار الشقق</h4>
    <p>
    لنفترض نموذج تعلم آلي يتنبأ بسعر شقة = <strong>300,000€</strong><br>
    متوسط التنبؤ لجميع الشقق = <strong>310,000€</strong><br>
    الميزات: المساحة (50 م²)، الطابق (2)، قرب حديقة (نعم)، حظر القطط (نعم)
    </p>
</div>
""", unsafe_allow_html=True)

# Simulated SHAP values
features = ['Area (50m²)\nالمساحة', 'Floor (2nd)\nالطابق', 'Park nearby\nقرب حديقة', 'Cat ban\nحظر القطط']
shap_values = [5000, -2000, 8000, -21000]
colors = ['#4facfe' if v > 0 else '#f5576c' for v in shap_values]

fig_shap = go.Figure()

fig_shap.add_trace(go.Bar(
    y=features,
    x=shap_values,
    orientation='h',
    marker_color=colors,
    text=[f"{v:+,}€" for v in shap_values],
    textposition='outside'
))

# Add baseline and prediction lines
fig_shap.add_vline(x=0, line_dash="dash", line_color="gray")

fig_shap.update_layout(
    title="قيم SHAP للتنبؤ بسعر الشقة | SHAP Values for Apartment Price Prediction",
    xaxis_title="مساهمة SHAP (€) | SHAP Contribution",
    yaxis_title="الميزات | Features",
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_shap, use_container_width=True)

# Verification
st.markdown("""
<div class="formula-box">
    <h4>✅ التحقق: خاصية الكفاءة | Verification: Efficiency Property</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
\sum_i \phi_i = f(x) - E[f(x)]
''')

st.latex(r'''
5000 + (-2000) + 8000 + (-21000) = -10000 = 300000 - 310000 \quad \checkmark
''')

# Three Axioms
st.markdown("---")
st.markdown("## 📜 البديهيات الثلاث | The Three Axioms")

st.markdown("""
SHAP جذاب بشكل خاص للاقتصاد وتدقيق المخاطر لأنه يُرضي ثلاث خصائص بديهية من نظرية الألعاب:

SHAP is particularly attractive for economics and risk auditing because it satisfies three axiomatic properties from game theory:
""")

axioms = st.columns(3)

with axioms[0]:
    st.markdown("""
    <div class="axiom-box">
        <h4>1️⃣ الدقة المحلية (الكفاءة)</h4>
        <h4>Local Accuracy (Efficiency)</h4>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    \sum_{i=1}^{n} \phi_i = f(x) - E[f(x)]
    ''')
    
    st.markdown("""
    **اقتصادياً**: 100% من الانحراف المتوقع يُنسب إلى محركات محددة بدون بقايا غير مفسرة.
    
    **Economically**: 100% of predicted deviation is attributed to specific drivers without unexplained residuals.
    """)

with axioms[1]:
    st.markdown("""
    <div class="axiom-box">
        <h4>2️⃣ الاتساق</h4>
        <h4>Consistency</h4>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    إذا تغير النموذج بحيث زادت أو بقيت المساهمة الهامشية للميزة كما هي، فإن قيمة SHAP لن تنخفض.
    
    If model changes such that a feature's marginal contribution increases or stays same, its SHAP value won't decrease.
    """)
    
    st.markdown("""
    **اقتصادياً**: يتيح مقارنات موثوقة بين إصدارات النماذج (مثل: نموذج Q1 vs نموذج Q2).
    
    **Economically**: Enables reliable comparisons between model versions.
    """)

with axioms[2]:
    st.markdown("""
    <div class="axiom-box">
        <h4>3️⃣ الغياب (اللاعب الخامل)</h4>
        <h4>Missingness (Dummy Player)</h4>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    v(S \cup \{i\}) = v(S) \Rightarrow \phi_i = 0
    ''')
    
    st.markdown("""
    الميزة الغائبة أو التي ليس لها تأثير تحصل على قيمة SHAP صفر.
    
    A missing or no-impact feature receives a SHAP value of zero.
    """)

# SHAP Variants
st.markdown("---")
st.markdown("## 🔧 متغيرات SHAP | SHAP Variants")

variants_col1, variants_col2 = st.columns(2)

with variants_col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h3>🌐 Kernel SHAP</h3>
        <span class="term-box">Model-Agnostic</span>
        <span class="term-box arabic-term">لا يعتمد على النموذج</span>
        <hr>
        <p>تقريب يعتمد على الانحدار الخطي المرجح محلياً. يعمل مع أي نموذج كصندوق أسود.</p>
        <p>Approximation based on locally weighted linear regression. Works with any model as black box.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    \min_g \sum_{z' \in Z} \pi_x(z') \left[ f(h_x(z')) - g(z') \right]^2
    ''')

with variants_col2:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>🌲 Tree SHAP</h3>
        <span class="term-box">Tree-Optimized</span>
        <span class="term-box arabic-term">محسّن للأشجار</span>
        <hr>
        <p>محسّن للنماذج الشجرية مثل XGBoost و Random Forest. شائع جداً في تسجيل الائتمان.</p>
        <p>Optimized for tree-based models like XGBoost and Random Forest. Very common in credit scoring.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("**التعقيد**: $O(TLD^2)$ بدلاً من $O(TL2^M)$")

# Global vs Local Interpretation
st.markdown("---")
st.markdown("## 🔍 التفسير المحلي والعالمي | Local vs Global Interpretation")

st.markdown("""
<div class="info-card card-mint">
    <h4>🎯 الميزة الرئيسية لـ SHAP | SHAP's Main Advantage</h4>
    <p>
    SHAP يوفر <strong>ازدواجية فريدة</strong>: تفسير محلي (لتنبؤ فردي) وتفسير عالمي (تجميع القيم المطلقة عبر البيانات).
    </p>
</div>
""", unsafe_allow_html=True)

# Simulated global importance
np.random.seed(42)
n_samples = 100
global_features = ['Interest Rate\nمعدل الفائدة', 'Debt-to-Income\nنسبة الدين', 
                   'Credit History\nالتاريخ الائتماني', 'Employment\nالتوظيف', 'Collateral\nالضمان']

# Simulate SHAP values for multiple samples
shap_matrix = np.random.randn(n_samples, 5) * np.array([2, 1.5, 1.2, 0.8, 0.5])

fig_summary = go.Figure()

for i, feature in enumerate(global_features):
    fig_summary.add_trace(go.Box(
        y=[feature] * n_samples,
        x=shap_matrix[:, i],
        name=feature,
        orientation='h',
        marker_color=['#4facfe', '#667eea', '#f093fb', '#00f2fe', '#f5576c'][i],
        boxpoints='all',
        jitter=0.3,
        pointpos=0
    ))

fig_summary.update_layout(
    title="SHAP Summary Plot: توزيع قيم SHAP لكل ميزة | Distribution of SHAP Values per Feature",
    xaxis_title="قيمة SHAP | SHAP Value",
    yaxis_title="الميزات | Features",
    showlegend=False,
    height=500,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_summary, use_container_width=True)

# Example: Credit Scoring
st.markdown("---")
st.markdown("## 💳 مثال تطبيقي: تسجيل الائتمان | Application: Credit Scoring")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>📊 التفسير العالمي</h4>
        <p>
        قد يكشف التحليل العالمي أن <strong>"معدلات الفائدة"</strong> هي العامل الأكثر أهمية للتنبؤ 
        بحالات التخلف عن سداد الرهن العقاري بشكل عام.
        </p>
        <h4>📊 Global Interpretation</h4>
        <p>
        Global analysis might reveal that <strong>"Interest Rates"</strong> is the most important 
        factor for predicting mortgage defaults overall.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-pink">
        <h4>🎯 التفسير المحلي</h4>
        <p>
        لكن التحليل المحلي لعميل محدد قد يُظهر أن العامل الحاسم كان 
        <strong>"نسبة الدين إلى الدخل"</strong> المرتفعة بشكل غير عادي.
        </p>
        <h4>🎯 Local Interpretation</h4>
        <p>
        But local analysis for a specific client might show the key factor was an 
        unusually high <strong>"Debt-to-Income Ratio"</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Waterfall plot example
st.markdown("### 📊 Waterfall Plot: تفسير تنبؤ فردي")

# Create waterfall data
waterfall_features = ['Base Value\nالقيمة الأساسية', 'Interest Rate\n+معدل الفائدة', 
                      'Credit History\n+التاريخ الائتماني', 'Debt-to-Income\n+نسبة الدين',
                      'Employment\n+التوظيف', 'Collateral\n+الضمان', 'Final Prediction\nالتنبؤ النهائي']
waterfall_values = [0.3, 0.15, 0.08, 0.2, -0.05, 0.02, 0.7]

fig_waterfall = go.Figure(go.Waterfall(
    name="SHAP",
    orientation="v",
    measure=["absolute", "relative", "relative", "relative", "relative", "relative", "total"],
    x=waterfall_features,
    y=[0.3, 0.15, 0.08, 0.2, -0.05, 0.02, 0.7],
    text=[f"{v:.2f}" for v in waterfall_values],
    textposition="outside",
    connector={"line": {"color": "#667eea"}},
    increasing={"marker": {"color": "#4facfe"}},
    decreasing={"marker": {"color": "#f5576c"}},
    totals={"marker": {"color": "#f093fb"}}
))

fig_waterfall.update_layout(
    title="SHAP Waterfall: من القيمة الأساسية إلى التنبؤ النهائي",
    yaxis_title="احتمالية التخلف | Default Probability",
    height=450,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_waterfall, use_container_width=True)

# Limitations
st.markdown("---")
st.markdown("## ⚠️ القيود والتحديات | Limitations & Challenges")

limitations = st.columns(2)

with limitations[0]:
    st.markdown("""
    <div class="info-card card-peach">
        <h4>⏱️ التكلفة الحسابية</h4>
        <p>
        عدد التحالفات الممكنة ينمو أسياً مع عدد الميزات: $2^n$
        </p>
        <h4>⏱️ Computational Cost</h4>
        <p>
        Number of possible coalitions grows exponentially: $2^n$
        </p>
    </div>
    """, unsafe_allow_html=True)

with limitations[1]:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>🔗 افتراض الاستقلالية</h4>
        <p>
        SHAP القياسي يفترض استقلالية الميزات، مما قد يخلق سيناريوهات غير واقعية في السلاسل الزمنية.
        </p>
        <h4>🔗 Independence Assumption</h4>
        <p>
        Standard SHAP assumes feature independence, which can create unrealistic scenarios in time series.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
            border-radius: 12px; color: white;">
    <p>📖 إعداد: الدكتور مروان رودان | Dr. Merwan Roudan</p>
</div>
""", unsafe_allow_html=True)
