#!/usr/bin/env python3
"""Generate Part 2 SVG figures: Ch4 (4-1..4-4) and Ch5 (5-1..5-4)."""

from svg_kit import (
    C_BLUE, C_BLUE_LT, C_PURPLE, C_PURPLE_LT, C_TEAL, C_TEAL_LT,
    C_GREEN, C_GREEN_LT, C_AMBER, C_AMBER_LT, C_RED, C_RED_LT,
    C_ORANGE, C_ORANGE_LT, C_TEXT, C_SUB, C_MUTED, C_BORDER, C_GRID, C_BG, C_WHITE,
    FONT_SANS, FONT_MIXED, FONT_MATH,
    sub, sup, icon, panel, card, badge_num, arrow, poly_arrow, pill, render_page,
)


def fig4_1():
    """图 4-1: 联合嵌入预测架构（JEPA）前向数据流、反向梯度流与参数耦合全景图."""
    body = "\n".join([
        f'<rect x="40" y="130" width="1120" height="584" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        # Top raw input
        card(390, 148, 420, 68, "原始完整输入 v（图像 / 视频块序列）", [
            "左侧切取可见上下文块 B_x；右侧保留完整未遮挡序列 I",
        ], color=C_BLUE, icon_name="image", fill=C_BLUE_LT, top_bar=False),
        poly_arrow("M 510 216 L 510 236 L 340 236 L 340 264", C_BLUE, 2.4),
        poly_arrow("M 690 216 L 690 236 L 860 236 L 860 264", C_TEAL, 2.4),
        # Context Encoder
        card(190, 270, 300, 96, "上下文编码器 E_θ（在线）", [
            "仅处理可见上下文块 B_x",
            ("输出表征 s_x（参与梯度更新）", C_BLUE, "700"),
        ], color=C_BLUE, icon_name="encoder"),
        # EMA arrow between encoders
        arrow(490, 318, 702, 318, C_TEAL, 2.8, dashed=True, label="EMA 更新: ξ ← mξ + (1−m)θ"),
        # Target Encoder
        card(710, 270, 300, 96, "目标编码器 E_ξ（动量）", [
            "浏览完整未遮挡序列 I",
            ("输出全图语义 S_full（无梯度）", C_TEAL, "700"),
        ], color=C_TEAL, icon_name="shield"),
        # Down arrows
        arrow(340, 366, 340, 412, C_BLUE, 2.6, label="s_x", label_dy=0),
        arrow(860, 366, 860, 412, C_TEAL, 2.6, label="S_full", label_dy=0),
        # Condition variable
        card(56, 422, 114, 88, "条件 c", ["位置/动作", "潜变量 z"], color=C_PURPLE, icon_name="compass", fill=C_PURPLE_LT, top_bar=False, title_size=12.5, line_size=10.5),
        arrow(170, 466, 188, 466, C_PURPLE, 2.4),
        # Predictor
        card(190, 418, 300, 98, "表征空间预测器 P_φ（瓶颈）", [
            "窄宽度 Transformer 条件预测",
            ("输出预测目标表征 ŝ_y", C_PURPLE, "700"),
        ], color=C_PURPLE, icon_name="predictor"),
        # LayerNorm + Slice
        card(710, 418, 300, 98, "LayerNorm & 目标索引切片", [
            "标准化全图目标表征特征",
            ("提取目标块切片 s_y", C_TEAL, "700"),
        ], color=C_TEAL, icon_name="layers"),
        # Stop gradient
        arrow(860, 516, 860, 542, C_AMBER, 2.4, dashed=True),
        pill(754, 544, 212, 30, "停止梯度 sg[s_y]（阻断回传）", C_AMBER, font_size=11),
        # To loss
        poly_arrow("M 340 516 L 340 598 L 400 598", C_PURPLE, 2.6),
        poly_arrow("M 860 574 L 860 598 L 800 598", C_AMBER, 2.4, dashed=True),
        # Loss Card
        card(406, 578, 388, 72, "表征空间预测损失  L = D(ŝ_y, sg[s_y])", [
            "L1 / Smooth L1 / 归一化 L2（无像素重建项）",
        ], color=C_GREEN, icon_name="target", fill=C_GREEN_LT, top_bar=False),
        # Backprop note
        poly_arrow("M 406 628 L 48 628 L 48 318 L 182 318", C_GREEN, 2.2, dashed=True),
        pill(260, 662, 680, 32, "反向传播梯度 ∇_φ L, ∇_θ L 仅更新 P_φ 与 E_θ；目标编码器 E_ξ 梯度恒为零", C_GREEN, font_size=11.5),
    ])
    render_page("fig4_1_jepa_overview", "图 4-1", "联合嵌入预测架构（JEPA）数据流与参数耦合全景图",
                "完整展示在线编码器 E_θ、EMA 目标编码器 E_ξ、条件预测器 P_φ 与停止梯度 sg[s_y] 的协同机制。",
                "第二部分 JEPA 的核心设计 · 第 4 章 联合嵌入架构", "4-1", body)


def fig4_2():
    """图 4-2: L2、L1 与平滑 L1 (β = 1.0) 的梯度幅值 |∂L/∂e| 随残差 |e| 的变化曲线."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        f'<rect x="130" y="172" width="930" height="440" rx="8" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        # Grid
        f'<g stroke="{C_GRID}" stroke-width="1" stroke-dasharray="4 4">'
        + "".join(f'<line x1="130" y1="{612 - i*80}" x2="1060" y2="{612 - i*80}"/>' for i in range(1, 6))
        + "".join(f'<line x1="{130 + i*180}" y1="172" x2="{130 + i*180}" y2="612"/>' for i in range(1, 5))
        + '</g>',
        # Axes
        arrow(130, 612, 130, 160, C_TEXT, 2.5),
        arrow(130, 612, 1082, 612, C_TEXT, 2.5),
        f'<text x="148" y="182" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">梯度幅值 |∂L / ∂e|</text>',
        f'<text x="1032" y="652" text-anchor="end" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">残差幅值 |e|</text>',
        # Y ticks
        "".join(f'<text x="116" y="{616 - i*80}" text-anchor="end" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">{i}</text>' for i in range(6)),
        # X ticks
        "".join(f'<text x="{130 + i*180}" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">{i}</text>' for i in range(6)),
        # Vertical beta line
        f'<line x1="310" y1="532" x2="310" y2="612" stroke="{C_GREEN}" stroke-width="1.8" stroke-dasharray="5 3"/>',
        pill(268, 646, 84, 24, "β = 1.0", C_GREEN, font_size=11),
        # L2 line: y = x (0,0) to (5,5)
        f'<line x1="130" y1="612" x2="1030" y2="212" stroke="{C_RED}" stroke-width="3.2" stroke-linecap="round"/>',
        # L1 dashed line: constant 1
        f'<line x1="130" y1="532" x2="1030" y2="532" stroke="{C_AMBER}" stroke-width="2.6" stroke-dasharray="8 5"/>',
        # Smooth L1: linear from 0 to beta=1, then flat 1
        f'<polyline points="130,612 310,532 1030,532" fill="none" stroke="{C_GREEN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<circle cx="310" cy="532" r="7" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        f'<circle cx="130" cy="612" r="6" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        # Legend Cards
        card(172, 198, 290, 96, "L2 损失（梯度无界）", [
            ("|∂L/∂e| = |e| 线性暴涨", C_RED, "700"),
            "对突发遮挡与异常噪声极度敏感",
        ], color=C_RED, icon_name="noise", fill=C_RED_LT),
        card(612, 396, 360, 108, "L1 损失（恒定封顶）", [
            ("|∂L/∂e| = 1（全区间恒定）", C_AMBER, "700"),
            "抗离群值能力强，但零点梯度跳变",
        ], color=C_AMBER, icon_name="warn", fill=C_AMBER_LT),
        card(354, 548, 410, 56, "平滑 L1（β = 1.0）：JEPA 推荐", [
            "|e|<β 为平滑二次区；|e|≥β 封顶为 1",
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT, top_bar=False, line_size=11),
    ])
    render_page("fig4_2_loss_gradients", "图 4-2", "L2、L1 与平滑 L1 (β = 1.0) 的梯度幅值对比",
                "平滑 L1 在小误差处保持二次平滑收敛，在大误差处自动封顶以抵抗突发遮挡与高熵离群噪声。",
                "第二部分 JEPA 的核心设计 · 第 4 章 联合嵌入架构", "4-2", body)


def fig4_3():
    """图 4-3: 训练步 Step t 的六阶段执行时序."""
    steps = [
        ("1", "前向传播", "在线编码器 f_θ(x) + 预测器 g_φ\n目标编码器包裹在 no_grad()", C_BLUE, "encoder"),
        ("2", "反向传播", "loss.backward() 执行梯度回传\nDDP 钩子自动 AllReduce 平均", C_PURPLE, "wave"),
        ("3", "梯度累积", "若启用 Gradient Accumulation\n仅满 K 个 micro-batch 放行", C_TEAL, "layers"),
        ("4", "优化器更新", "clip_grad_norm_ 梯度裁剪\noptimizer.step(): θ_{t−1} → θ_t", C_ORANGE, "gear"),
        ("5", "EMA 同步", "在 step() 之后立即更新\nθ̄_t ← m_t θ̄_{t−1} + (1−m_t) θ_t", C_GREEN, "shield"),
        ("6", "清空梯度", "zero_grad(set_to_none=True)\n进入下一步迭代 Step t+1", C_AMBER, "bolt"),
    ]
    parts = [
        pill(440, 144, 320, 32, "Step t 开始（单次分布式训练迭代）", C_TEXT, fill=C_BG, text_color=C_TEXT, font_size=12.5),
        arrow(600, 176, 600, 206, C_BLUE, 2.4),
    ]
    for i, (num, title, desc, col, ic) in enumerate(steps):
        row = i // 3
        col_idx = i % 3
        if row == 0:
            x = 70 + col_idx * 370
        else:
            x = 70 + (2 - col_idx) * 370
        y = 212 + row * 224
        lns = desc.split("\n")
        parts.append(card(x, y, 320, 142, f"{num}. {title}", lns, color=col, icon_name=ic))
        if i == 0:
            parts.append(arrow(x + 320, y + 71, x + 364, y + 71, C_BLUE, 2.6))
        elif i == 1:
            parts.append(arrow(x + 320, y + 71, x + 364, y + 71, C_PURPLE, 2.6))
        elif i == 2:
            parts.append(arrow(x + 160, y + 142, x + 160, y + 218, C_TEAL, 2.6, label="累积完成", label_dy=0))
        elif i == 3:
            parts.append(arrow(x, y + 71, x - 44, y + 71, C_ORANGE, 2.6))
        elif i == 4:
            parts.append(arrow(x, y + 71, x - 44, y + 71, C_GREEN, 2.6))
    parts.append(poly_arrow("M 230 578 L 230 638 L 970 638 L 970 600", C_AMBER, 2.2, dashed=True))
    parts.append(pill(460, 622, 280, 30, "循环进入 Step t+1（θ̄ 始终滞后于 θ）", C_GREEN, font_size=11.5))
    render_page("fig4_3_ema_step_timeline", "图 4-3", "单步训练迭代中的前向、反向与 EMA 同步时序",
                "EMA 动量更新必须严格在 optimizer.step() 完成参数更新之后执行，确保目标分支平滑稳定。",
                "第二部分 JEPA 的核心设计 · 第 4 章 联合嵌入架构", "4-3", "\n".join(parts))


def fig4_4():
    """图 4-4: MoCo、BYOL、DINO 与 JEPA 四代动量编码器架构演进对比."""
    rows = [
        ("1", "MoCo（对比学习时代）", "裁剪视图1 → 在线编码器 → MLP 投影", "裁剪视图2 → EMA 编码器 → MLP 投影", "InfoNCE（65536 负样本队列）", C_AMBER, "puzzle"),
        ("2", "BYOL（非对比连续回归）", "强增强视图1 → 在线编码器 → MLP 投影 → 预测头", "强增强视图2 → EMA 编码器 → MLP 投影 (sg)", "归一化 L2 距离（无负样本）", C_PURPLE, "dual"),
        ("3", "DINO（非对比自蒸馏）", "局部/全局裁剪 → 学生 ViT → 投影 → Softmax(τ_s)", "全局裁剪视图 → 教师 ViT(EMA) → 中心化+锐化(τ_t)", "交叉熵 H(P_t, P_s)", C_TEAL, "brain"),
        ("4", "JEPA（联合嵌入条件预测）", "可见上下文块 → 上下文 ViT → 条件预测器(位置/动作/z)", "完整未遮挡图 → 目标 ViT(EMA) → LN → 切片 (sg)", "Smooth L1 / L1（表征空间）", C_GREEN, "cube"),
    ]
    parts = []
    for i, (num, title, top_flow, bot_flow, loss, col, ic) in enumerate(rows):
        y = 136 + i * 146
        fill = C_GREEN_LT if i == 3 else C_WHITE
        parts.append(f'<g filter="url(#shadow-sm)">')
        parts.append(f'<rect x="46" y="{y}" width="1108" height="122" rx="14" fill="{fill}" stroke="{col}" stroke-width="{"2.2" if i==3 else "1.4"}"/>')
        parts.append(f'<rect x="46" y="{y}" width="8" height="122" rx="4" fill="{col}"/>')
        parts.append(badge_num(88, y + 61, num, col, 15))
        parts.append(icon(ic, 114, y + 18, col, 26))
        parts.append(f'<text x="150" y="{y + 37}" font-family={FONT_SANS} font-size="15" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<rect x="114" y="{y + 52}" width="668" height="24" rx="6" fill="{C_BLUE_LT}"/>')
        parts.append(f'<text x="128" y="{y + 68}" font-family={FONT_MIXED} font-size="11.5" fill="{C_TEXT}">在线：{top_flow}</text>')
        parts.append(f'<rect x="114" y="{y + 84}" width="668" height="24" rx="6" fill="{C_BG}"/>')
        parts.append(f'<text x="128" y="{y + 100}" font-family={FONT_MIXED} font-size="11.5" fill="{C_SUB}">目标：{bot_flow}</text>')
        parts.append(arrow(784, y + 64, 830, y + 72, col, 2.2))
        parts.append(arrow(784, y + 96, 830, y + 84, col, 2.0, dashed=True))
        parts.append(f'<rect x="838" y="{y + 48}" width="290" height="58" rx="10" fill="{C_WHITE}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="983" y="{y + 72}" text-anchor="middle" font-family={FONT_SANS} font-size="11" fill="{C_SUB}">损失函数 / 目标空间</text>')
        parts.append(f'<text x="983" y="{y + 92}" text-anchor="middle" font-family={FONT_MIXED} font-size="12" font-weight="700" fill="{col}">{loss}</text>')
        parts.append('</g>')
        if i < 3:
            parts.append(arrow(600, y + 122, 600, y + 144, C_MUTED, 2.0))
    render_page("fig4_4_momentum_evolution", "图 4-4", "MoCo、BYOL、DINO 与 JEPA 四代动量编码器架构对比",
                "从依赖巨量负样本队列到无负样本自蒸馏，再到摆脱人工强增强的 JEPA 条件预测。",
                "第二部分 JEPA 的核心设计 · 第 4 章 联合嵌入架构", "4-4", "\n".join(parts))


def fig5_1():
    """图 5-1: 损失势垒：坍塌吸收盆地 vs. 有效语义谷底."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        f'<rect x="130" y="172" width="940" height="450" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        arrow(130, 622, 130, 162, C_TEXT, 2.5),
        arrow(130, 622, 1086, 622, C_TEXT, 2.5),
        f'<text x="148" y="190" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">损失 L(θ)</text>',
        f'<text x="1040" y="654" text-anchor="end" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_TEXT}">表征方差 / 有效秩</text>',
        # Potential curve with barrier
        '<path d="M 160 220 C 210 470, 260 568, 340 568 C 440 568, 500 320, 580 320 C 660 320, 720 568, 840 568 C 940 568, 990 420, 1030 250 L 1030 622 L 160 622 Z" fill="#fef3c7" fill-opacity="0.28"/>',
        f'<path d="M 160 220 C 210 470, 260 568, 340 568 C 440 568, 500 320, 580 320 C 660 320, 720 568, 840 568 C 940 568, 990 420, 1030 250" fill="none" stroke="{C_BLUE}" stroke-width="4" stroke-linecap="round"/>',
        # Barrier card
        f'<circle cx="580" cy="320" r="8.5" fill="{C_AMBER}" stroke="{C_WHITE}" stroke-width="2"/>',
        card(436, 198, 288, 78, "防坍塌机制建立的势垒", [
            "方差正则 / EMA / 停止梯度",
            "阻断优化轨迹滑入零点盆地",
        ], color=C_AMBER, icon_name="shield", fill=C_AMBER_LT),
        arrow(580, 276, 580, 308, C_AMBER, 2.2),
        # Left collapse basin
        f'<circle cx="340" cy="568" r="9" fill="{C_RED}" stroke="{C_WHITE}" stroke-width="2"/>',
        card(192, 412, 268, 96, "坍塌吸收盆地（失败）", [
            ("W → 0,  Var → 0", C_RED, "700"),
            "梯度与方差双重消失，所有输入",
            "映射为同一常向量",
        ], color=C_RED, icon_name="cross", fill=C_RED_LT),
        arrow(340, 508, 340, 554, C_RED, 2.0),
        # Right valid semantic valley
        f'<circle cx="840" cy="568" r="9.5" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        card(704, 412, 284, 96, "非坍塌语义谷底（目标）", [
            ("Var ≈ 1,  Cov ≈ 0", C_GREEN, "700"),
            "有效秩高，跨视图语义精准对齐，",
            "兼顾线性可分与几何区分度",
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT),
        arrow(840, 508, 840, 554, C_GREEN, 2.0),
    ])
    render_page("fig5_1_collapse_barrier", "图 5-1", "防坍塌机制在优化地形中建立的势垒",
                "无约束时优化极易坠入坍塌吸收盆地；防坍塌机制通过抬高中间势垒将解稳定在有效语义谷底。",
                "第二部分 JEPA 的核心设计 · 第 5 章 避免表征坍塌", "5-1", body)


def fig5_2():
    """图 5-2: 表征空间的三种几何状态（三维示意投影）."""
    def box3d(x, y, title, rank_txt, desc, color, ic, dots_svg):
        ox, oy = x + 170, y + 236
        return (
            f'<g filter="url(#shadow-sm)">'
            f'<rect x="{x}" y="{y}" width="346" height="492" rx="15" fill="{C_WHITE}" stroke="{color}" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="346" height="7" rx="3.5" fill="{color}"/>'
            + icon(ic, x + 20, y + 24, color, 28)
            + f'<text x="{x + 58}" y="{y + 44}" font-family={FONT_SANS} font-size="16" font-weight="700" fill="{color}">{title}</text>'
            + pill(x + 24, y + 66, 298, 28, rank_txt, color, font_size=11.5)
            # 3D axes
            + arrow(ox, oy, ox, oy - 115, C_MUTED, 1.8)
            + arrow(ox, oy, ox + 115, oy, C_MUTED, 1.8)
            + arrow(ox, oy, ox - 72, oy + 72, C_MUTED, 1.8)
            + f'<text x="{ox + 10}" y="{oy - 108}" font-family={FONT_MATH} font-size="13" fill="{C_SUB}">z₃</text>'
            + f'<text x="{ox + 118}" y="{oy + 5}" font-family={FONT_MATH} font-size="13" fill="{C_SUB}">z₂</text>'
            + f'<text x="{ox - 88}" y="{oy + 84}" font-family={FONT_MATH} font-size="13" fill="{C_SUB}">z₁</text>'
            + dots_svg
            + f'<rect x="{x + 22}" y="{y + 392}" width="302" height="76" rx="10" fill="{C_BG}" stroke="{C_BORDER}"/>'
            + f'<text x="{x + 173}" y="{y + 424}" text-anchor="middle" font-family={FONT_SANS} font-size="12.5" font-weight="700" fill="{C_TEXT}">{desc[0]}</text>'
            + f'<text x="{x + 173}" y="{y + 448}" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">{desc[1]}</text>'
            + '</g>'
        )

    dots_a = f'<circle cx="222" cy="396" r="11" fill="{C_RED}" stroke="{C_WHITE}" stroke-width="2.5"/><circle cx="222" cy="396" r="24" fill="{C_RED}" opacity="0.14"/>'
    dots_b = (
        f'<ellipse cx="600" cy="396" rx="82" ry="18" transform="rotate(-14 600 396)" fill="{C_AMBER}" opacity="0.14" stroke="{C_AMBER}" stroke-dasharray="4 3"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="{C_AMBER}"/>' for cx, cy in [(545,408),(566,400),(586,396),(608,392),(628,386),(648,382),(576,405),(616,395)])
    )
    dots_c = (
        f'<circle cx="976" cy="390" r="82" fill="{C_GREEN}" opacity="0.10" stroke="{C_GREEN}" stroke-dasharray="4 3"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="{C_GREEN}"/>' for cx, cy in [(940,342),(986,326),(1026,356),(928,398),(972,374),(1018,402),(950,438),(1002,442),(1038,384),(922,366),(986,412),(962,350)])
    )
    body = "\n".join([
        box3d(52, 160, "(A) 完全坍塌", "rank = 0,  erank = 1", ("全部样本缩于单点", "表征失去一切判别力"), C_RED, "cross", dots_a),
        box3d(427, 160, "(B) 维度坍塌", "r ≪ d,  erank ≈ r", ("被压扁在低维子平面", "大量通道方差趋零休眠"), C_AMBER, "warn", dots_b),
        box3d(802, 160, "(C) 健康饱满表征", "erank ≈ 0.5d ~ 0.85d", ("撑满多尺度语义空间", "高信息量且低通道冗余"), C_GREEN, "check", dots_c),
    ])
    render_page("fig5_2_geometry_states", "图 5-2", "表征空间的三种典型几何状态（三维示意投影）",
                "从完全坍塌的单点，到维度坍塌的扁平子空间，再到健康饱满的多尺度语义表征。",
                "第二部分 JEPA 的核心设计 · 第 5 章 避免表征坍塌", "5-2", body)


def fig5_3():
    """图 5-3: 对比方法（按样本行推开）vs. 非对比特征正则（按通道列去相关）的矩阵几何对照."""
    body = "\n".join([
        pill(390, 128, 420, 32, "批量表征矩阵 Z ∈ ℝ^{B×d}（B 个样本，d 个特征维度）", C_BLUE, font_size=12.5),
        # Left Panel: Contrastive (row-wise)
        panel(40, 186, 540, 520, "对比方法 (InfoNCE)：作用在行与行之间", C_PURPLE, C_PURPLE_LT),
        # Matrix rows
        "".join(
            f'<rect x="92" y="{240 + i*54}" width="320" height="40" rx="8" fill="{C_WHITE}" stroke="{C_PURPLE}" stroke-width="1.3"/>'
            f'<text x="114" y="{265 + i*54}" font-family={FONT_MIXED} font-size="13" font-weight="700" fill="{C_TEXT}">样本 {lbl} : z_{idx}ᵀ</text>'
            for i, (lbl, idx) in enumerate([("1", "1"), ("2", "2"), ("3", "3"), ("B", "B")])
        ),
        # Push-apart arrows
        arrow(434, 260, 482, 260, C_PURPLE, 2.2),
        arrow(434, 314, 482, 314, C_PURPLE, 2.2),
        arrow(434, 368, 482, 368, C_PURPLE, 2.2),
        arrow(434, 422, 482, 422, C_PURPLE, 2.2),
        f'<line x1="486" y1="252" x2="486" y2="430" stroke="{C_PURPLE}" stroke-width="2.5" stroke-dasharray="5 3"/>',
        f'<text x="518" y="346" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_PURPLE}">拉远</text>',
        card(74, 492, 472, 178, "计算特征：B×B 相似度矩阵", [
            "• 在样本维度上强行推开不同实例的向量",
            ("• 复杂度 O(B²d)，需大批量负样本支撑", C_RED, "700"),
            "• 易产生假负样本碰撞（同类物体被推远）",
            "• 通过均匀性防止单点坍塌",
        ], color=C_PURPLE, icon_name="search"),
        # Right Panel: Non-contrastive feature regularization (column-wise)
        panel(620, 186, 540, 520, "非对比正则 (VICReg / Barlow)：作用在列与列之间", C_GREEN, C_GREEN_LT),
        "".join(
            f'<rect x="{682 + i*68}" y="240" width="54" height="206" rx="8" fill="{C_WHITE}" stroke="{C_GREEN}" stroke-width="1.3"/>'
            f'<text x="{709 + i*68}" y="274" text-anchor="middle" font-family={FONT_MIXED} font-size="12.5" font-weight="700" fill="{C_GREEN}">c{lbl}</text>'
            + arrow(709 + i*68, 294, 709 + i*68, 422, C_GREEN, 2.0)
            for i, lbl in enumerate(["₁", "₂", "₃", "₄", "…", "d"])
        ),
        card(654, 492, 472, 178, "计算特征：d×d 协方差矩阵", [
            ("① 每列方差 ≥ γ（直接防止完全坍塌）", C_GREEN, "700"),
            ("② 不同列正交 / 协方差 → 0（防止维度坍塌）", C_TEAL, "700"),
            "• 复杂度 O(Bd²)，随批大小 B 线性扩展",
            "• 彻底摆脱负样本与超大 batch size 约束",
        ], color=C_GREEN, icon_name="chart"),
    ])
    render_page("fig5_3_row_vs_col", "图 5-3", "对比方法（行推开）与非对比特征正则（列去相关）的矩阵对照",
                "InfoNCE 在 B×B 样本行间施压；VICReg / Barlow Twins 直接约束 d×d 特征列的方差与正交性。",
                "第二部分 JEPA 的核心设计 · 第 5 章 避免表征坍塌", "5-3", body)


def fig5_4():
    """图 5-4: DirectPred 隐式动力学：表征主轴方差 s_i 随跨时空可预测性 κ_i 的相变分岔."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}" stroke-width="1.2"/>',
        f'<rect x="130" y="172" width="940" height="440" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        # Zero horizontal axis
        arrow(130, 422, 1080, 422, C_TEXT, 2.4),
        arrow(130, 612, 130, 162, C_TEXT, 2.4),
        f'<text x="148" y="190" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">方差演化速率 ds_i / dt</text>',
        f'<text x="1044" y="452" text-anchor="end" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">主轴方差 s_i</text>',
        # Shaded expansion region
        '<path d="M 270 422 C 350 230, 620 230, 740 422 Z" fill="#dcfce7" opacity="0.55"/>',
        # High predictability curve (green)
        f'<path d="M 156 540 C 210 470, 240 422, 270 422 C 350 230, 620 230, 740 422 C 800 500, 860 555, 920 590" fill="none" stroke="{C_GREEN}" stroke-width="4" stroke-linecap="round"/>',
        # Low predictability noise curve (red dashed, always below 0)
        f'<path d="M 156 472 C 320 538, 600 568, 920 598" fill="none" stroke="{C_RED}" stroke-width="3" stroke-dasharray="8 5"/>',
        # Fixed points
        f'<circle cx="270" cy="422" r="7" fill="{C_AMBER}" stroke="{C_WHITE}" stroke-width="2"/>',
        f'<circle cx="740" cy="422" r="9.5" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2.5"/>',
        pill(666, 444, 148, 28, "稳定不动点 s_i* > 0", C_GREEN, font_size=11),
        pill(420, 344, 170, 28, "膨胀区 (ds_i/dt > 0)", C_GREEN, font_size=11),
        # Explanation cards
        card(610, 198, 424, 108, "高可预测语义方向（κ_i 接近 1）", [
            ("ds_i/dt > 0：方差自发膨胀", C_GREEN, "700"),
            "并稳定锚定于非零稳态不动点 s_i* > 0，",
            "表征天然不会坍塌为零。",
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT),
        card(240, 496, 420, 100, "低可预测噪声方向（κ_i ≈ 0）", [
            ("曲线全程位于横轴下方（ds_i/dt < 0）", C_RED, "700"),
            "噪声维度方差持续衰减并被自动滤除至 0。",
        ], color=C_RED, icon_name="noise", fill=C_RED_LT),
    ])
    render_page("fig5_4_directpred_dynamics", "图 5-4", "DirectPred 隐式动力学与可预测性相变分岔",
                "高可预测语义主轴方差自发膨胀至非零不动点；低可预测噪声主轴方差自动衰减归零。",
                "第二部分 JEPA 的核心设计 · 第 5 章 避免表征坍塌", "5-4", body)


if __name__ == "__main__":
    for fn in [fig4_1, fig4_2, fig4_3, fig4_4, fig5_1, fig5_2, fig5_3, fig5_4]:
        fn()
