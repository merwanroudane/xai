# -*- coding: utf-8 -*-
"""
Page 1: Propagation Methods - LRP and Integrated Gradients
طرق الانتشار
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="Propagation Methods | طرق الانتشار",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .page-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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
    
    .formula-box {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f4fd 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 2px solid #667eea;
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
    
    .step-number {
        display: inline-flex;
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 50%;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        font-size: 1.2rem;
        margin-right: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Page Header
st.markdown("""
<div class="page-header">
    <h1>📊 طرق الانتشار | Propagation Methods</h1>
    <p>Layer-wise Relevance Propagation (LRP) & Integrated Gradients</p>
</div>
""", unsafe_allow_html=True)

# Introduction
st.markdown("## 🎯 نظرة عامة | Overview")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h3>ما هي طرق الانتشار؟</h3>
        <p style="font-family: 'Tajawal', sans-serif; line-height: 1.8;">
        طرق الانتشار هي تقنيات <strong>"جوهرية" (White-box)</strong> تستغل البنية الداخلية للشبكات العصبية
        لتتبع تدفق المعلومات. تعمل عن طريق حساب مساهمة كل ميزة من خلال تتبع المساهمات من مخرجات النموذج 
        إلى مدخلاته.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>What are Propagation Methods?</h3>
        <p style="line-height: 1.8;">
        Propagation methods are <strong>"intrinsic" (White-box)</strong> techniques that leverage the internal 
        structure of neural networks to trace information flow. They work by computing feature importance through 
        tracking contributions from model outputs back to inputs.
        </p>
    </div>
    """, unsafe_allow_html=True)

# LRP Section
st.markdown("---")
st.markdown("## 🧠 Layer-wise Relevance Propagation (LRP)")
st.markdown("### الانتشار طبقة بطبقة للملاءمة")

st.markdown("""
<div class="info-card card-pink">
    <span class="term-box">Layer-wise Relevance Propagation</span>
    <span class="term-box arabic-term">الانتشار العكسي للأهمية</span>
    <p style="margin-top: 1rem;">
    تقنية تفسيرية تعمل على تفكيك تنبؤ الشبكة العصبية إلى مساهمات الخلايا العصبية المدخلة مع الحفاظ على 
    قاعدة الحفظ (Conservation Rule).
    </p>
</div>
""", unsafe_allow_html=True)

# LRP Principle Visualization
st.markdown("### 📐 مبدأ الحفظ | Conservation Principle")

fig_lrp = go.Figure()

# Create neural network layers visualization
layers_x = [1, 3, 5, 7]
layers_neurons = [4, 5, 4, 1]
colors = ['#4facfe', '#667eea', '#f093fb', '#00f2fe']

# Draw neurons
for l_idx, (x, n_neurons) in enumerate(zip(layers_x, layers_neurons)):
    y_positions = np.linspace(1, 5, n_neurons)
    
    fig_lrp.add_trace(go.Scatter(
        x=[x] * n_neurons,
        y=y_positions,
        mode='markers',
        marker=dict(size=30, color=colors[l_idx]),
        name=f'Layer {l_idx}',
        hovertemplate=f'Layer {l_idx}<br>Neuron %{{pointNumber}}'
    ))

# Add relevance flow arrows
fig_lrp.add_annotation(
    x=7.5, y=3,
    ax=8.5, ay=3,
    xref='x', yref='y',
    axref='x', ayref='y',
    showarrow=True,
    arrowhead=2,
    arrowsize=2,
    arrowwidth=3,
    arrowcolor='#f093fb'
)

fig_lrp.add_annotation(
    x=8.7, y=3,
    text="R = f(x)",
    showarrow=False,
    font=dict(size=14, color='#f093fb')
)

# Add backward arrow
for i in range(len(layers_x) - 1):
    fig_lrp.add_annotation(
        x=layers_x[i] + 0.5, y=0.5,
        ax=layers_x[i + 1] - 0.5, ay=0.5,
        xref='x', yref='y',
        axref='x', ayref='y',
        showarrow=True,
        arrowhead=2,
        arrowsize=1.5,
        arrowwidth=2,
        arrowcolor='#667eea'
    )

fig_lrp.add_annotation(
    x=4, y=0.2,
    text="← Relevance Propagation | انتشار الأهمية →",
    showarrow=False,
    font=dict(size=12, color='#667eea')
)

fig_lrp.update_layout(
    title="LRP: الانتشار العكسي للأهمية | Backward Relevance Propagation",
    showlegend=True,
    xaxis=dict(visible=False, range=[0, 9]),
    yaxis=dict(visible=False, range=[0, 6]),
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_lrp, use_container_width=True)

# LRP Formula
st.markdown("### 📏 الصيغ الرياضية | Mathematical Formulas")

st.markdown("""
<div class="formula-box">
    <h4>قاعدة LRP الأساسية | Basic LRP Rule (LRP-0)</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
R_j = \sum_k \frac{a_j w_{jk}}{\sum_j a_j w_{jk}} R_k
''')

st.markdown("""
حيث:
- $R_j$ : الأهمية المنسوبة للخلية العصبية $j$ في الطبقة السفلى
- $R_k$ : الأهمية من الخلية العصبية $k$ في الطبقة العليا  
- $a_j$ : تنشيط الخلية العصبية $j$
- $w_{jk}$ : الوزن بين الخليتين

Where:
- $R_j$ : Relevance attributed to neuron $j$ in lower layer
- $R_k$ : Relevance from neuron $k$ in upper layer
- $a_j$ : Activation of neuron $j$
- $w_{jk}$ : Weight between neurons
""")

st.markdown("""
<div class="formula-box">
    <h4>قاعدة LRP-ε | LRP-ε Rule (Stabilized)</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
R_j = \sum_k \frac{a_j w_{jk}}{\epsilon + \sum_j a_j w_{jk}} R_k
''')

st.markdown("""
<div class="formula-box">
    <h4>قاعدة LRP-γ | LRP-γ Rule (Positive Contributions)</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
R_j = \sum_k \frac{a_j (w_{jk} + \gamma w_{jk}^+)}{\sum_j a_j (w_{jk} + \gamma w_{jk}^+)} R_k
''')

st.markdown("""
المعامل $γ$ يتحكم في مدى تفضيل المساهمات الإيجابية. كلما زاد $γ$، تبدأ المساهمات السلبية بالاختفاء.

The parameter $γ$ controls how much positive contributions are favored. As $γ$ increases, negative contributions disappear.
""")

# LRP Properties
st.markdown("### ✅ خصائص LRP | LRP Properties")

props = st.columns(3)

with props[0]:
    st.markdown("""
    <div class="info-card card-mint">
        <h4>🔄 Conservation</h4>
        <h4>الحفظ</h4>
        <hr>
        <p>مجموع الأهميات في كل طبقة يساوي قيمة التنبؤ</p>
    </div>
    """, unsafe_allow_html=True)
    st.latex(r'\sum_j R_j^{(l)} = \sum_k R_k^{(l+1)}')

with props[1]:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>📊 Decomposition</h4>
        <h4>التفكيك</h4>
        <hr>
        <p>التنبؤ النهائي يتفكك إلى مساهمات المدخلات</p>
    </div>
    """, unsafe_allow_html=True)
    st.latex(r'f(x) = \sum_i R_i')

with props[2]:
    st.markdown("""
    <div class="info-card card-pink">
        <h4>🎯 Locality</h4>
        <h4>المحلية</h4>
        <hr>
        <p>التفسير خاص بكل مثال على حدة</p>
    </div>
    """, unsafe_allow_html=True)

# Integrated Gradients Section
st.markdown("---")
st.markdown("## 📈 Integrated Gradients")
st.markdown("### التكاملات المتدرجة")

st.markdown("""
<div class="info-card card-blue">
    <span class="term-box">Integrated Gradients</span>
    <span class="term-box arabic-term">التكاملات المتدرجة</span>
    <p style="margin-top: 1rem;">
    طريقة تجمع التدرجات على طول مسار خطي من خط الأساس إلى المدخل الحالي. تُرضي بديهية الاكتمال 
    (Completeness Axiom) مما يضمن أن مجموع الإسنادات يساوي تماماً الفرق بين تنبؤ النموذج وتنبؤ خط الأساس.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 📐 الصيغة الرياضية | Mathematical Formula")

st.markdown("""
<div class="formula-box">
    <h4>Integrated Gradients Formula</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
IG_i(x) = (x_i - x'_i) \times \int_{\alpha=0}^{1} \frac{\partial F(x' + \alpha(x - x'))}{\partial x_i} d\alpha
''')

st.markdown("""
حيث:
- $x$ : المدخل الحالي (Input)
- $x'$ : خط الأساس (Baseline) - عادة صفر أو متوسط البيانات
- $F$ : دالة النموذج
- $α$ : معامل الاستيفاء من 0 إلى 1

Where:
- $x$ : Current input
- $x'$ : Baseline - typically zero or data mean
- $F$ : Model function
- $α$ : Interpolation parameter from 0 to 1
""")

# Visualization of Integrated Gradients Path
st.markdown("### 📊 تصور مسار التكامل | Integration Path Visualization")

# Create path visualization
alpha_values = np.linspace(0, 1, 50)
baseline = np.array([0, 0])
input_point = np.array([3, 4])

path_x = baseline[0] + alpha_values * (input_point[0] - baseline[0])
path_y = baseline[1] + alpha_values * (input_point[1] - baseline[1])

# Simulated gradient magnitudes along path
gradient_magnitude = np.sin(alpha_values * np.pi) * 2 + 0.5

fig_ig = go.Figure()

# Path line
fig_ig.add_trace(go.Scatter(
    x=path_x, y=path_y,
    mode='lines',
    line=dict(color='#667eea', width=4, dash='dash'),
    name='Integration Path | مسار التكامل'
))

# Gradient arrows along path
for i in range(0, len(alpha_values), 5):
    fig_ig.add_annotation(
        x=path_x[i], y=path_y[i],
        ax=path_x[i] + 0.3 * gradient_magnitude[i],
        ay=path_y[i] + 0.3 * gradient_magnitude[i],
        xref='x', yref='y',
        axref='x', ayref='y',
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor='#f093fb'
    )

# Baseline point
fig_ig.add_trace(go.Scatter(
    x=[baseline[0]], y=[baseline[1]],
    mode='markers+text',
    marker=dict(size=20, color='#4facfe', symbol='circle'),
    text=["Baseline (x')"],
    textposition='bottom center',
    name="خط الأساس | Baseline"
))

# Input point
fig_ig.add_trace(go.Scatter(
    x=[input_point[0]], y=[input_point[1]],
    mode='markers+text',
    marker=dict(size=20, color='#f093fb', symbol='star'),
    text=["Input (x)"],
    textposition='top center',
    name="المدخل | Input"
))

fig_ig.update_layout(
    title="Integrated Gradients: مسار التكامل من خط الأساس إلى المدخل",
    xaxis_title="Feature 1 | الميزة 1",
    yaxis_title="Feature 2 | الميزة 2",
    height=450,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_ig, use_container_width=True)

# Completeness Axiom
st.markdown("### ✅ بديهية الاكتمال | Completeness Axiom")

st.markdown("""
<div class="formula-box">
    <h4>Completeness: مجموع الإسنادات = الفرق في التنبؤ</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
\sum_{i=1}^{n} IG_i(x) = F(x) - F(x')
''')

st.markdown("""
<div class="info-card card-mint">
    <h4>💡 أهمية هذه الخاصية في المالية</h4>
    <p>
    في التدقيق المالي، يجب تبرير كل نقطة أساس في تغيير توقع المخاطر. بديهية الاكتمال تضمن أن 100% من 
    الانحراف المتوقع يُنسب إلى محركات محددة دون بقايا غير مفسرة.
    </p>
    <h4>💡 Importance in Finance</h4>
    <p>
    In financial auditing, each basis point change in risk prediction must be justified. The completeness 
    axiom ensures that 100% of predicted deviation is attributed to specific drivers without unexplained residuals.
    </p>
</div>
""", unsafe_allow_html=True)

# Application in Finance: Deep Factor Networks
st.markdown("---")
st.markdown("## 💼 التطبيق في التمويل | Application in Finance")
st.markdown("### شبكات العوامل العميقة | Deep Factor Networks")

st.markdown("""
<div class="info-card card-purple">
    <h4>🏦 دراسة Nakagawa et al. (2019)</h4>
    <p style="line-height: 1.8;">
    استخدموا LRP لتقييم المساهمة الديناميكية لعوامل متعددة (المخاطر، القيمة، الحجم) في شبكة عصبية مدربة 
    للتنبؤ بعوائد الأسهم. أظهرت النتائج تباينات كبيرة مقارنة بمقاييس الحساسية الخطية التقليدية.
    </p>
</div>
""", unsafe_allow_html=True)

# Create factor importance visualization
factors = ['Risk\nالمخاطر', 'Value\nالقيمة', 'Size\nالحجم', 'Momentum\nالزخم', 'Quality\nالجودة']
linear_importance = [0.3, 0.25, 0.2, 0.15, 0.1]
lrp_expansion = [0.15, 0.35, 0.25, 0.18, 0.07]
lrp_crisis = [0.45, -0.1, 0.3, 0.25, 0.1]

fig_factors = go.Figure()

fig_factors.add_trace(go.Bar(
    name='Linear Correlation | الارتباط الخطي',
    x=factors, y=linear_importance,
    marker_color='#4facfe'
))

fig_factors.add_trace(go.Bar(
    name='LRP (Expansion) | فترة التوسع',
    x=factors, y=lrp_expansion,
    marker_color='#667eea'
))

fig_factors.add_trace(go.Bar(
    name='LRP (Crisis) | فترة الأزمة',
    x=factors, y=lrp_crisis,
    marker_color='#f093fb'
))

fig_factors.update_layout(
    title="مقارنة أهمية العوامل: الارتباط الخطي vs LRP | Factor Importance: Linear vs LRP",
    xaxis_title="العوامل | Factors",
    yaxis_title="الأهمية | Importance",
    barmode='group',
    height=450,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_factors, use_container_width=True)

st.markdown("""
<div class="info-card card-pink">
    <h4>📌 النتيجة الرئيسية | Key Finding</h4>
    <p>
    بينما أظهر الارتباط الخطي تعرضاً ثابتاً لعوامل معينة، كشف تحليل LRP أن الشبكة العصبية التقطت 
    <strong>تعرضات غير خطية تعتمد على النظام</strong>. على سبيل المثال، عامل "القيمة" يمكن أن يكون له 
    تأثير إيجابي مهيمن خلال فترات التعافي الاقتصادي ولكنه يصبح غير ذي صلة أو سلبياً خلال أزمات السيولة.
    </p>
</div>
""", unsafe_allow_html=True)

# Summary Table
st.markdown("---")
st.markdown("## 📋 ملخص المقارنة | Comparison Summary")

comparison_data = {
    'الخاصية | Property': ['نوع الوصول | Access Type', 'بديهية الاكتمال | Completeness', 
                           'الاستقرار | Stability', 'السرعة | Speed', 'حساسية خط الأساس | Baseline Sensitivity'],
    'LRP': ['White-box', '✅ نعم', 'عالي مع LRP-ε', 'سريع', 'لا يحتاج'],
    'Integrated Gradients': ['White-box', '✅ نعم', 'متوسط', 'متوسط', '⚠️ حساس']
}

df_comp = pd.DataFrame(comparison_data)

fig_table = go.Figure(data=[go.Table(
    header=dict(
        values=['<b>الخاصية | Property</b>', '<b>LRP</b>', '<b>Integrated Gradients</b>'],
        fill_color='#667eea',
        font=dict(color='white', size=14),
        align='center',
        height=40
    ),
    cells=dict(
        values=[df_comp['الخاصية | Property'], df_comp['LRP'], df_comp['Integrated Gradients']],
        fill_color=[['#ffeef8', '#e8f4fd', '#f3e8ff', '#fff5e8', '#e8fff4']],
        font=dict(size=13),
        align='center',
        height=35
    )
)])

fig_table.update_layout(height=280)
st.plotly_chart(fig_table, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 12px; color: white;">
    <p>📖 إعداد: الدكتور مروان رودان | Dr. Merwan Roudan</p>
</div>
""", unsafe_allow_html=True)
