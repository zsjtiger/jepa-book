#!/usr/bin/env python3
"""Generate Part 1 SVG figures: Preface (0-1), Ch2 (2-1..2-3), Ch3 (3-1..3-3)."""

from svg_kit import (
    C_BLUE, C_BLUE_LT, C_PURPLE, C_PURPLE_LT, C_TEAL, C_TEAL_LT,
    C_GREEN, C_GREEN_LT, C_AMBER, C_AMBER_LT, C_RED, C_RED_LT,
    C_ORANGE, C_ORANGE_LT, C_TEXT, C_SUB, C_MUTED, C_BORDER, C_GRID, C_BG, C_WHITE,
    FONT_SANS, FONT_MIXED, FONT_MATH,
    sub, sup, icon, panel, card, badge_num, arrow, poly_arrow, pill, render_page,
)


def fig0_1():
    body = "\n".join([
        # Central Title Card
        '<g filter="url(#shadow)">',
        f'<rect x="260" y="132" width="680" height="72" rx="16" fill="url(#jepa-grad)" stroke="{C_GREEN}" stroke-width="2"/>',
        icon("cube", 282, 150, C_GREEN, 36),
        f'<text x="612" y="166" text-anchor="middle" font-family={FONT_SANS} font-size="18" font-weight="700" fill="{C_GREEN}">《JEPA：在表征空间中预测世界》全书结构脉络</text>',
        f'<text x="612" y="190" text-anchor="middle" font-family={FONT_MIXED} font-size="12.5" fill="{C_SUB}">从理论动机 → 架构设计 → 图像与视频扩展 → 迈向自主世界模型</text>',
        "</g>",
        # Spine lines from title
        poly_arrow(f"M 600 204 L 600 232 L 210 232 L 210 264", C_BLUE, 2.4),
        arrow(600, 204, 600, 264, C_PURPLE, 2.4),
        poly_arrow(f"M 600 204 L 600 232 L 990 232 L 990 264", C_TEAL, 2.4),
        # Part 1 Card
        card(60, 272, 300, 198, "第一部分：背景与动机", [
            ("第 1 章  为什么要在像素之外预测", C_TEXT, "700"),
            ("第 2 章  能量模型与预测的统一视角", C_TEXT, "700"),
            ("第 3 章  数学基础与符号体系", C_TEXT, "700"),
            ("信息论 · 维度灾难 · 能量塑形", C_SUB, "400"),
        ], color=C_BLUE, icon_name="compass", fill=C_WHITE),
        # Arrow 1 -> 2
        arrow(360, 371, 442, 371, C_BLUE, 2.8, label="理论铺垫"),
        # Part 2 Card
        card(450, 272, 300, 198, "第二部分：核心设计", [
            ("第 4 章  联合嵌入架构", C_TEXT, "700"),
            ("第 5 章  避免表征坍塌", C_TEXT, "700"),
            ("第 6 章  掩码预测策略", C_TEXT, "700"),
            ("第 7 章  JEPA 与 Transformer", C_TEXT, "700"),
        ], color=C_PURPLE, icon_name="layers", fill=C_WHITE),
        # Arrow 2 -> 3
        arrow(750, 371, 832, 371, C_PURPLE, 2.8, label="模块组装"),
        # Part 3 Card
        card(840, 272, 300, 198, "第三部分：图像到视频", [
            ("第 8 章  I-JEPA：图像表征预测", C_TEXT, "700"),
            ("第 9 章  V-JEPA：视频时序理解", C_TEXT, "700"),
            ("第 10 章 更大规模的视频世界模型", C_TEXT, "700"),
            ("时空管块 · 规模化策展与评估", C_SUB, "400"),
        ], color=C_TEAL, icon_name="video", fill=C_WHITE),
        # Arrow 3 -> 4
        arrow(990, 470, 990, 520, C_GREEN, 2.8, label="世界模型", label_dy=0),
        # Part 4 Card
        card(690, 528, 450, 178, "第四部分：迈向世界模型", [
            ("第 11 章  规划与控制（Latent MPC / CEM）", C_TEXT, "700"),
            ("第 12 章  JEPA 与通用智能（分层世界模型）", C_TEXT, "700"),
            ("第 13 章  未来的应用（自动驾驶 / 具身机器人）", C_TEXT, "700"),
        ], color=C_GREEN, icon_name="robot", fill=C_GREEN_LT),
        # Arrow 4 -> Appendix
        arrow(690, 617, 518, 617, C_AMBER, 2.6, dashed=True, label="参考与实现"),
        # Appendix Card
        card(60, 528, 450, 178, "附录 A / B / C（工具与资源）", [
            ("附录 A  全局符号表（统一记号对照）", C_TEXT, "700"),
            ("附录 B  核心 PyTorch 代码实现骨架", C_TEXT, "700"),
            ("附录 C  延伸阅读论文与开源生态资源", C_TEXT, "700"),
        ], color=C_AMBER, icon_name="database", fill=C_AMBER_LT),
    ])
    render_page("fig0_1_book_roadmap", "图 0-1", "全书结构脉络与学习路线图",
                "四大部分递进衔接理论动机、核心架构、图像/视频规模化与世界模型规划，辅以三项工程附录。",
                "前言 · 全书导读", "0-1", body)


def fig2_1():
    """图 2-1: 给定固定上下文 x 时，能量地形 E_θ(x, y) 随候选目标 y 变化的一维剖面."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="576" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        f'<rect x="61" y="133" width="1078" height="574" rx="15" fill="url(#subtle-dots)" opacity="0.45"/>',
        # Gridlines
        f'<g stroke="{C_GRID}" stroke-width="1" stroke-dasharray="4 4">'
        f'<line x1="140" y1="260" x2="1080" y2="260"/>'
        f'<line x1="140" y1="390" x2="1080" y2="390"/>'
        f'<line x1="140" y1="520" x2="1080" y2="520"/>'
        f'</g>',
        # Axes
        arrow(140, 620, 140, 175, C_TEXT, 2.5),
        arrow(140, 620, 1085, 620, C_TEXT, 2.5),
        f'<text x="158" y="192" font-family={FONT_MIXED} font-size="14" font-weight="700" fill="{C_TEXT}">能量 E{sub("θ")}(x, y)</text>',
        f'<text x="1032" y="652" font-family={FONT_MIXED} font-size="14" font-weight="700" fill="{C_TEXT}">候选目标 y</text>',
        # Shaded fill under energy curve
        '<path d="M 190 220 C 245 480, 290 568, 370 568 C 460 568, 520 265, 600 265 C 680 265, 740 568, 830 568 C 910 568, 955 480, 1010 220 L 1010 620 L 190 620 Z" fill="#dbeafe" fill-opacity="0.28"/>',
        # Energy curve
        f'<path d="M 190 220 C 245 480, 290 568, 370 568 C 460 568, 520 265, 600 265 C 680 265, 740 568, 830 568 C 910 568, 955 480, 1010 220" fill="none" stroke="{C_BLUE}" stroke-width="4" stroke-linecap="round"/>',
        # High energy ridge vertical guide
        f'<line x1="600" y1="265" x2="600" y2="620" stroke="{C_RED}" stroke-width="1.8" stroke-dasharray="6 4"/>',
        f'<circle cx="600" cy="265" r="9" fill="{C_RED}" stroke="{C_WHITE}" stroke-width="2.5"/>',
        # Ridge warning card
        card(452, 160, 296, 86, "高能量山脊（物理禁止）", [
            ("两合法模态的算术均值 y_avg", C_RED, "700"),
            "确定性 MSE 回归会落在此山脊顶",
        ], color=C_RED, icon_name="warn", fill=C_RED_LT),
        f'<text x="600" y="644" text-anchor="middle" font-family={FONT_MIXED} font-size="13" font-weight="700" fill="{C_RED}">y_avg（模糊平均）</text>',
        # Left cliff & right cliff labels
        pill(196, 224, 152, 28, "高能量峭壁（不合理）", C_AMBER),
        pill(852, 224, 152, 28, "高能量峭壁（不合理）", C_AMBER),
        # Valley 1 (Left turn)
        f'<line x1="370" y1="568" x2="370" y2="620" stroke="{C_GREEN}" stroke-width="1.8" stroke-dasharray="5 3"/>',
        f'<circle cx="370" cy="568" r="9.5" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2.5"/>',
        card(244, 422, 240, 86, "低能量谷底 1（合法）", [
            ("y₁* ：路口左转", C_GREEN, "700"),
            "物理合理、高兼容度未来",
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT),
        arrow(370, 508, 370, 554, C_GREEN, 2.0),
        f'<text x="370" y="644" text-anchor="middle" font-family={FONT_MATH} font-size="14" font-weight="700" fill="{C_GREEN}">y₁*</text>',
        # Valley 2 (Right turn)
        f'<line x1="830" y1="568" x2="830" y2="620" stroke="{C_GREEN}" stroke-width="1.8" stroke-dasharray="5 3"/>',
        f'<circle cx="830" cy="568" r="9.5" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2.5"/>',
        card(716, 422, 240, 86, "低能量谷底 2（合法）", [
            ("y₂* ：路口右转", C_GREEN, "700"),
            "物理合理、高兼容度未来",
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT),
        arrow(830, 508, 830, 554, C_GREEN, 2.0),
        f'<text x="830" y="644" text-anchor="middle" font-family={FONT_MATH} font-size="14" font-weight="700" fill="{C_GREEN}">y₂*</text>',
    ])
    render_page("fig2_1_energy_landscape", "图 2-1", "固定上下文 x 下能量地形 Eθ(x, y) 的一维剖面",
                "多模态未来对应多个低能量谷底；确定性 MSE 回归坍缩至两合法模态之间的高能量山脊。",
                "第一部分 背景与动机 · 第 2 章 能量模型与预测的统一视角", "2-1", body)


def fig2_2():
    """图 2-2: 对比式能量塑形 vs. 正则化/架构式能量塑形的几何机制对比."""
    body = "\n".join([
        # Left Panel: Contrastive
        panel(40, 140, 540, 560, "(A) 对比方法：外部逐点“打桩”推高", C_RED, C_RED_LT),
        f'<rect x="70" y="182" width="480" height="310" rx="12" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        arrow(102, 448, 102, 206, C_TEXT, 2.2),
        arrow(102, 448, 526, 448, C_TEXT, 2.2),
        f'<text x="114" y="218" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_TEXT}">能量 E</text>',
        f'<text x="415" y="476" font-family={FONT_MIXED} font-size="11.5" fill="{C_SUB}">高维表征空间 ℝ{sup("d")}</text>',
        # Wavy contrastive curve with sharp peaks & leak
        f'<path d="M 122 396 C 148 396, 158 265, 180 265 C 202 265, 212 392, 232 392 C 252 392, 260 280, 280 280 C 296 280, 302 426, 326 426 C 350 426, 360 270, 382 270 C 402 270, 412 398, 434 398 C 456 398, 466 268, 488 268 C 504 268, 512 378, 520 398" fill="none" stroke="{C_RED}" stroke-width="3"/>',
        # Pushing up negative sample dots
        f'<circle cx="180" cy="265" r="6" fill="{C_RED}"/>', arrow(180, 294, 180, 274, C_RED, 1.8),
        f'<circle cx="280" cy="280" r="6" fill="{C_RED}"/>', arrow(280, 309, 280, 289, C_RED, 1.8),
        f'<circle cx="382" cy="270" r="6" fill="{C_RED}"/>', arrow(382, 299, 382, 279, C_RED, 1.8),
        f'<circle cx="488" cy="268" r="6" fill="{C_RED}"/>', arrow(488, 297, 488, 277, C_RED, 1.8),
        # Data valley
        f'<circle cx="326" cy="426" r="7.5" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        f'<text x="326" y="466" text-anchor="middle" font-family={FONT_SANS} font-size="11" font-weight="700" fill="{C_GREEN}">数据低谷</text>',
        pill(136, 224, 174, 24, "负样本逐点推高", C_RED, font_size=10.5),
        card(70, 516, 480, 156, "几何瓶颈：维度诅咒导致“漏风坍塌”", [
            ("• 在 d 维空间封堵 2^d 个正交方向", C_TEXT, "400"),
            ("• 所需负样本数量随表征维度 d 指数膨胀", C_RED, "700"),
            ("• 任何未覆盖方向都将出现低能“漏孔”", C_SUB, "400"),
            ("• 依赖超大 batch size 或巨型动量队列", C_SUB, "400"),
        ], color=C_RED, icon_name="noise", fill=C_WHITE),
        # Right Panel: Regularized / Architectural (JEPA)
        panel(620, 140, 540, 560, "(B) 正则化 / 架构方法 (JEPA)：限制体积容量", C_GREEN, C_GREEN_LT),
        f'<rect x="650" y="182" width="480" height="310" rx="12" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        arrow(682, 448, 682, 206, C_TEXT, 2.2),
        arrow(682, 448, 1106, 448, C_TEXT, 2.2),
        f'<text x="694" y="218" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_TEXT}">能量 E</text>',
        f'<text x="995" y="476" font-family={FONT_MIXED} font-size="11.5" fill="{C_SUB}">高维表征空间 ℝ{sup("d")}</text>',
        # Clean quadratic bowl
        f'<path d="M 718 228 Q 768 426, 896 426 Q 1024 426, 1074 228 L 1074 448 L 718 448 Z" fill="#dcfce7" opacity="0.4"/>',
        f'<path d="M 718 228 Q 768 426, 896 426 Q 1024 426, 1074 228" fill="none" stroke="{C_GREEN}" stroke-width="3.6" stroke-linecap="round"/>',
        f'<circle cx="896" cy="426" r="8" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        f'<text x="896" y="466" text-anchor="middle" font-family={FONT_SANS} font-size="11" font-weight="700" fill="{C_GREEN}">低谷（健康数据流形）</text>',
        # Inward capacity walls
        arrow(730, 320, 810, 320, C_TEAL, 2.0, dashed=True),
        arrow(1062, 320, 982, 320, C_TEAL, 2.0, dashed=True),
        pill(772, 260, 248, 28, "信息容量 / 方差 / 架构约束", C_TEAL, font_size=11),
        f'<text x="896" y="308" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">物理上禁止能量曲面大面积贴地</text>',
        card(650, 516, 480, 156, "核心优势：无需外部大海捞针式负采样", [
            ("• 直接限制低能量区域的“体积”容量", C_TEXT, "400"),
            ("• 非数据区域随约束自然抬高形成陡壁", C_GREEN, "700"),
            ("• 摆脱大批量负样本与假负样本冲突", C_SUB, "400"),
            ("• 适合高维连续图像、视频与机器人控制", C_SUB, "400"),
        ], color=C_GREEN, icon_name="shield", fill=C_WHITE),
    ])
    render_page("fig2_2_energy_shaping", "图 2-2", "对比式能量塑形与正则化/架构式能量塑形的几何对照",
                "对比学习需在高维空间逐点推高负样本；JEPA 通过容量与架构约束直接锁住低能量体积。",
                "第一部分 背景与动机 · 第 2 章 能量模型与预测的统一视角", "2-2", body)


def fig2_3():
    """图 2-3: 潜变量 JEPA (Latent-Variable JEPA) 完整信息流与容量约束."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        # Top latent variable card
        card(360, 160, 480, 108, "受限潜变量 z ∈ Z（处理多模态不确定性）", [
            "信息容量受限机制：低维瓶颈 / 离散码本 / 稀疏约束 / KL 正则",
            ("仅吸收上下文无法预测的未来合理分支变量", C_PURPLE, "700"),
        ], color=C_PURPLE, icon_name="latent", fill=C_PURPLE_LT),
        arrow(560, 268, 560, 342, C_PURPLE, 2.8, label="注入条件 z", label_dy=0),
        # Context encoder
        card(74, 348, 250, 118, "上下文 x", [
            ("编码器 E_θ(x) → s_x", C_BLUE, "700"),
            "在线分支，接收反向梯度",
            "仅编码可见上下文区域",
        ], color=C_BLUE, icon_name="encoder"),
        arrow(324, 407, 412, 407, C_BLUE, 2.8, label="s_x"),
        # Conditional Predictor
        card(420, 348, 280, 118, "条件预测器 P_φ", [
            ("ŝ_y = P_φ(s_x, z)", C_PURPLE, "700"),
            "结合上下文表征与潜变量 z",
            "生成候选未来语义表征",
        ], color=C_PURPLE, icon_name="predictor", fill=C_WHITE),
        # Arrow predictor -> Energy
        arrow(700, 407, 818, 407, C_PURPLE, 2.8, label="ŝ_y"),
        # Target encoder
        card(74, 518, 250, 118, "目标 y", [
            ("编码器 E_ξ(y) → s_y", C_TEAL, "700"),
            "EMA 动量更新分支",
            "提供稳定目标表征锚点",
        ], color=C_TEAL, icon_name="shield"),
        # Target -> Energy (with sg barrier)
        poly_arrow(f"M 324 577 L 966 577 L 966 474", C_AMBER, 2.6, dashed=True),
        pill(520, 562, 190, 26, "s_y（停止梯度 / EMA）", C_AMBER, font_size=11),
        # Energy box
        card(826, 348, 290, 118, "能量函数 E(x, y, z)", [
            ("E(x, y, z) = D(ŝ_y, s_y)", C_GREEN, "700"),
            "衡量预测表征与目标兼容度",
            "（平滑 L1 / L2 / 余弦距离）",
        ], color=C_GREEN, icon_name="energy", fill=C_GREEN_LT),
        # Elimination inference card at bottom
        arrow(971, 466, 971, 518, C_GREEN, 2.8),
        card(760, 526, 356, 128, "消元推断（Inference）", [
            ("F(x, y) = min_{z ∈ Z} E(x, y, z)", C_GREEN, "700"),
            "搜索最优潜变量解释多模态未来，",
            "避免预测退化为模糊的像素均值。",
            ("z* 提供不可预测变化的可解释坐标", C_SUB, "400"),
        ], color=C_GREEN, icon_name="target", fill=C_WHITE),
    ])
    render_page("fig2_3_latent_jepa", "图 2-3", "潜变量 JEPA（Latent-Variable JEPA）完整信息流与容量约束",
                "引入信息容量受限的潜变量 z，使能量模型能够表达多模态未来分布而不坍塌为平凡解。",
                "第一部分 背景与动机 · 第 2 章 能量模型与预测的统一视角", "2-3", body)


def fig3_1():
    """图 3-1: 熵、条件熵与互信息的几何关系（信息维恩图）."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="430" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        pill(470, 152, 260, 32, "联合熵  H(x, y)", C_TEXT, fill=C_WHITE, text_color=C_TEXT, font_size=13),
        # Three contiguous colored bands forming the exact info diagram from Ch3
        f'<rect x="130" y="218" width="320" height="218" rx="16" fill="{C_BLUE_LT}" stroke="{C_BLUE}" stroke-width="2.5"/>',
        f'<rect x="448" y="218" width="304" height="218" rx="0" fill="{C_GREEN_LT}" stroke="{C_GREEN}" stroke-width="3"/>',
        f'<rect x="750" y="218" width="320" height="218" rx="16" fill="{C_AMBER_LT}" stroke="{C_AMBER}" stroke-width="2.5"/>',
        # Left block
        icon("encoder", 274, 240, C_BLUE, 32),
        f'<text x="290" y="308" text-anchor="middle" font-family={FONT_MATH} font-size="22" font-weight="700" fill="{C_BLUE}">H(x | y)</text>',
        f'<text x="290" y="340" text-anchor="middle" font-family={FONT_SANS} font-size="14" font-weight="700" fill="{C_TEXT}">仅属于 x 的信息</text>',
        f'<text x="290" y="366" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">与目标 y 无关的输入冗余/干扰</text>',
        # Middle block
        icon("target", 584, 240, C_GREEN, 32),
        f'<text x="600" y="308" text-anchor="middle" font-family={FONT_MATH} font-size="22" font-weight="700" fill="{C_GREEN}">I(x; y)</text>',
        f'<text x="600" y="340" text-anchor="middle" font-family={FONT_SANS} font-size="14" font-weight="700" fill="{C_GREEN}">共享信息（可预测）</text>',
        f'<text x="600" y="366" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_TEXT}">JEPA 期望捕获的跨时空规律</text>',
        # Right block
        icon("uncertainty", 894, 240, C_AMBER, 32),
        f'<text x="910" y="308" text-anchor="middle" font-family={FONT_MATH} font-size="22" font-weight="700" fill="{C_AMBER}">H(y | x)</text>',
        f'<text x="910" y="340" text-anchor="middle" font-family={FONT_SANS} font-size="14" font-weight="700" fill="{C_TEXT}">仅属于 y 的信息</text>',
        f'<text x="910" y="366" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">不可预测的随机噪声 / 遮挡变化</text>',
        # Bracket bars below showing H(x) and H(y)
        f'<line x1="136" y1="468" x2="744" y2="468" stroke="{C_BLUE}" stroke-width="3"/>',
        f'<line x1="136" y1="458" x2="136" y2="478" stroke="{C_BLUE}" stroke-width="3"/>',
        f'<line x1="744" y1="458" x2="744" y2="478" stroke="{C_BLUE}" stroke-width="3"/>',
        pill(345, 480, 190, 28, "H(x) = H(x|y) + I(x;y)", C_BLUE, font_size=11.5),
        f'<line x1="456" y1="520" x2="1064" y2="520" stroke="{C_TEAL}" stroke-width="3"/>',
        f'<line x1="456" y1="510" x2="456" y2="530" stroke="{C_TEAL}" stroke-width="3"/>',
        f'<line x1="1064" y1="510" x2="1064" y2="530" stroke="{C_TEAL}" stroke-width="3"/>',
        pill(665, 526, 190, 28, "H(y) = I(x;y) + H(y|x)", C_TEAL, font_size=11.5),
        # Bottom identity cards
        card(60, 588, 344, 128, "恒等式 1：互信息对称性", [
            "I(x; y) = H(x) − H(x | y)",
            "       = H(y) − H(y | x)",
            ("衡量知道 x 后对 y 不确定性的消除量", C_SUB, "400"),
        ], color=C_GREEN, icon_name="check"),
        card(428, 588, 344, 128, "恒等式 2：联合熵分解", [
            "H(x, y) = H(x | y) + I(x; y) + H(y | x)",
            "        = H(x) + H(y) − I(x; y)",
            ("重叠部分即两者的最大共享结构", C_SUB, "400"),
        ], color=C_BLUE, icon_name="layers"),
        card(796, 588, 344, 128, "恒等式 3：JEPA 信息目标", [
            "最大化 I(s_x; s_y)，压缩 H(s_y | s_x)",
            "同时防止 H(s_y) → 0（避免坍塌）",
            ("仅保留跨时空可预测的最小充分统计", C_SUB, "400"),
        ], color=C_TEAL, icon_name="target"),
    ])
    render_page("fig3_1_info_venn", "图 3-1", "熵、条件熵与互信息的几何关系",
                "联合熵 H(x, y) 无损划分为输入特有信息 H(x|y)、可预测共享信息 I(x; y) 与未来噪声 H(y|x)。",
                "第一部分 背景与动机 · 第 3 章 数学基础与符号体系", "3-1", body)


def fig3_2():
    """图 3-2: 四种典型协方差特征值谱形态与有效秩对比（表征总维数 d = 64）."""
    def spectrum_panel(x, y, title, erank, desc, heights, color, icon_name):
        bars = []
        bw = 14
        gap = 4
        bx0 = x + 36
        by0 = y + 206
        for i, h in enumerate(heights):
            bh = h * 112
            bars.append(
                f'<rect x="{bx0 + i*(bw+gap)}" y="{by0 - bh:.1f}" width="{bw}" height="{bh:.1f}" rx="3" fill="{color}" opacity="{0.92 - i*0.025:.2f}"/>'
            )
        return (
            f'<g filter="url(#shadow-sm)">'
            f'<rect x="{x}" y="{y}" width="538" height="270" rx="14" fill="{C_WHITE}" stroke="{color}" stroke-width="1.5"/>'
            f'<rect x="{x}" y="{y}" width="538" height="7" rx="3.5" fill="{color}"/>'
            + icon(icon_name, x + 18, y + 22, color, 28)
            + f'<text x="{x + 56}" y="{y + 42}" font-family={FONT_MIXED} font-size="15.5" font-weight="700" fill="{color}">{title}</text>'
            + pill(x + 388, y + 22, 130, 26, f"erank = {erank}", color, font_size=11.5)
            + f'<text x="{x + 20}" y="{y + 72}" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">{desc}</text>'
            + f'<line x1="{bx0 - 6}" y1="{by0}" x2="{x + 508}" y2="{by0}" stroke="{C_MUTED}" stroke-width="1.6"/>'
            + f'<line x1="{bx0 - 6}" y1="{by0}" x2="{bx0 - 6}" y2="{y + 88}" stroke="{C_MUTED}" stroke-width="1.6"/>'
            + "".join(bars)
            + f'<text x="{x + 269}" y="{y + 236}" text-anchor="middle" font-family={FONT_SANS} font-size="11" fill="{C_SUB}">特征值序号 i（按降序排列，总维数 d = 64）</text>'
            + '</g>'
        )

    body = "\n".join([
        spectrum_panel(50, 140, "[形态 4] 完全坍塌", "1.00", "全部方差坍缩于 1 维，模型完全丧失区分能力",
                       [1.0] + [0.02]*23, C_RED, "cross"),
        spectrum_panel(612, 140, "[形态 3] 维度坍塌", "8.06", "仅 8 维活跃，其余 56 维休眠退化",
                       [0.85, 0.80, 0.72, 0.65, 0.56, 0.48, 0.36, 0.25] + [0.02]*16, C_AMBER, "warn"),
        spectrum_panel(50, 440, "[形态 2] 健康幂律谱", "54.99", "兼顾宏观主语义与细粒度视觉层次（推荐目标）",
                       [0.95/(i*0.18 + 1) for i in range(24)], C_GREEN, "check"),
        spectrum_panel(612, 440, "[形态 1] 理想各向同性", "64.00", "完全白化分布，无任何冗余维度相关性",
                       [0.62]*24, C_TEAL, "chart"),
    ])
    render_page("fig3_2_erank_spectra", "图 3-2", "四种典型协方差特征值谱形态与有效秩对比",
                "有效秩（erank）量化表征方差在各主轴的均匀分布程度（表征总维数 d = 64）。",
                "第一部分 背景与动机 · 第 3 章 数学基础与符号体系", "3-2", body)


def fig3_3():
    """图 3-3: 对称梯度流 vs. 停止梯度半梯度流计算图对比."""
    body = "\n".join([
        # Panel A: Symmetric gradient
        panel(40, 142, 1120, 266, "(A) 无停止梯度：双分支双向回传，快速合谋缩向零点", C_RED, C_RED_LT),
        card(90, 206, 130, 82, "参数 θ", ["共享权重"], color=C_BLUE, icon_name="gear"),
        arrow(220, 232, 314, 212, C_BLUE, 2.5),
        arrow(220, 264, 314, 298, C_BLUE, 2.5),
        card(322, 178, 200, 68, "在线分支 f(θ)", ["正常前向与回传"], color=C_PURPLE, icon_name="encoder"),
        card(322, 264, 200, 68, "目标分支 g(θ)", ["无截断，双向回传!"], color=C_RED, icon_name="noise"),
        arrow(522, 212, 608, 236, C_PURPLE, 2.5),
        arrow(522, 298, 608, 264, C_RED, 2.5),
        card(616, 202, 280, 96, "对称回归损失", [
            ("L = ½ ‖f(θ) − g(θ)‖²", C_RED, "700"),
            "两分支相互追逐，共同向零点收缩",
        ], color=C_RED, icon_name="target"),
        # Gradient formula callout
        f'<rect x="90" y="346" width="1020" height="44" rx="10" fill="{C_WHITE}" stroke="{C_RED}" stroke-width="1"/>',
        f'<text x="116" y="373" font-family={FONT_MIXED} font-size="13" font-weight="700" fill="{C_RED}">梯度回传：∂L/∂θ = (∂f/∂θ)ᵀ(f − g)  −  (∂g/∂θ)ᵀ(f − g)  ← 负号项将目标强行拉向零点（坍塌!）</text>',
        # Panel B: Stop-gradient
        panel(40, 442, 1120, 272, "(B) 施加停止梯度 sg[·]：单向追踪，反转坍塌符号", C_GREEN, C_GREEN_LT),
        card(90, 508, 130, 82, "参数 θ", ["仅在线更新"], color=C_BLUE, icon_name="gear"),
        arrow(220, 534, 314, 514, C_BLUE, 2.5),
        arrow(220, 566, 314, 600, C_TEAL, 2.5, dashed=True),
        card(322, 480, 200, 68, "在线分支 f(θ)", ["接收纯净追踪梯度"], color=C_PURPLE, icon_name="encoder"),
        card(322, 566, 200, 68, "目标分支 g(θ)", ["作为固定锚点输出"], color=C_TEAL, icon_name="shield"),
        arrow(522, 514, 608, 538, C_PURPLE, 2.5),
        arrow(522, 600, 608, 566, C_AMBER, 2.5, dashed=True),
        # Stop-grad barrier X
        f'<circle cx="566" cy="583" r="12" fill="{C_AMBER}"/>',
        f'<path d="M 561 578 L 571 588 M 571 578 L 561 588" stroke="{C_WHITE}" stroke-width="2.4" stroke-linecap="round"/>',
        card(616, 504, 280, 96, "半梯度回归损失", [
            ("L_sg = ½ ‖f(θ) − sg[g(θ)]‖²", C_GREEN, "700"),
            "sg[·] 处截断反向传播梯度",
        ], color=C_GREEN, icon_name="check"),
        # Gradient formula callout
        f'<rect x="90" y="650" width="1020" height="44" rx="10" fill="{C_WHITE}" stroke="{C_GREEN}" stroke-width="1"/>',
        f'<text x="116" y="677" font-family={FONT_MIXED} font-size="13" font-weight="700" fill="{C_GREEN}">半梯度更新：v_sg(θ) = (∂f/∂θ)ᵀ(f − g)  ← 仅驱动在线分支与预测器追赶稳定锚点目标</text>',
    ])
    render_page("fig3_3_stopgrad_graph", "图 3-3", "对称梯度流与停止梯度半梯度流计算图对比",
                "停止梯度 sg[·] 阻断了目标分支向零点合谋收缩的反向路径，形成稳定的单向追踪动力学。",
                "第一部分 背景与动机 · 第 3 章 数学基础与符号体系", "3-3", body)


if __name__ == "__main__":
    for fn in [fig0_1, fig2_1, fig2_2, fig2_3, fig3_1, fig3_2, fig3_3]:
        fn()
