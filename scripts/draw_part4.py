#!/usr/bin/env python3
"""Generate Part 4 SVG figures: Ch8 (8-1..8-4), Ch9 (9-1..9-3), Ch10 (10-1..10-4)."""

from svg_kit import (
    C_BLUE, C_BLUE_LT, C_PURPLE, C_PURPLE_LT, C_TEAL, C_TEAL_LT,
    C_GREEN, C_GREEN_LT, C_AMBER, C_AMBER_LT, C_RED, C_RED_LT,
    C_ORANGE, C_ORANGE_LT, C_TEXT, C_SUB, C_MUTED, C_BORDER, C_GRID, C_BG, C_WHITE,
    FONT_SANS, FONT_MIXED, FONT_MATH,
    icon, panel, card, badge_num, arrow, poly_arrow, pill, render_page,
)


def fig8_1():
    """图 8-1: I-JEPA 完整前向、多目标并行预测与 EMA 架构图."""
    body = "\n".join([
        f'<rect x="40" y="130" width="1120" height="584" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(390, 146, 420, 62, "完整输入图像 I  (B, 3, H, W)", [
            "切分为 N 个不重叠图块（如 14×14 = 196 token）",
        ], color=C_BLUE, icon_name="image", fill=C_BLUE_LT, top_bar=False),
        poly_arrow("M 510 208 L 510 228 L 310 228 L 310 250", C_TEAL, 2.4),
        poly_arrow("M 690 208 L 690 228 L 870 228 L 870 250", C_BLUE, 2.4),
        # Target branch
        panel(72, 258, 476, 290, "(1) 目标分支 [no_grad]", C_TEAL, C_TEAL_LT),
        card(100, 292, 420, 110, "目标编码器 f_θ̄（完整图像 N token）", [
            "• 输出全图语境化语义特征 H_tgt",
            "• 执行 LayerNorm 特征标准化",
            ("• 保持全局注意力交互，不截断背景语境", C_TEAL, "700"),
        ], color=C_TEAL, icon_name="shield"),
        arrow(310, 402, 310, 428, C_TEAL, 2.4),
        card(100, 434, 420, 96, "按 M = 4 个目标掩码 masks_pred 切片", [
            ("输出目标监督 s_y(1)..s_y(4) : [4B, K_t, d]", C_TEAL, "700"),
            "施加停止梯度 sg(s_y)",
        ], color=C_AMBER, icon_name="masked"),
        # Context branch
        panel(624, 258, 496, 290, "(2) 上下文分支 + (3) 预测器 [带梯度]", C_BLUE, C_BLUE_LT),
        card(652, 292, 440, 102, "上下文编码器 f_θ（仅可见块 ~46%）", [
            "按 masks_enc 抽取干净上下文 K_c 个可见块",
            ("输出上下文表征 s_x : [B, K_c, d]", C_BLUE, "700"),
        ], color=C_BLUE, icon_name="encoder"),
        arrow(872, 394, 872, 422, C_PURPLE, 2.4),
        card(652, 428, 440, 102, "预测器分支 g_φ（窄瓶颈 Transformer）", [
            "将 s_x 沿批次复制 M=4 份 + (mask_token + pos_tgt)",
            ("并行输出 ŝ_y(1)..ŝ_y(4) : [4B, K_t, d]", C_PURPLE, "700"),
        ], color=C_PURPLE, icon_name="predictor"),
        # Loss
        poly_arrow("M 310 548 L 310 598 L 390 598", C_AMBER, 2.4, dashed=True),
        poly_arrow("M 872 548 L 872 598 L 810 598", C_PURPLE, 2.4),
        card(396, 570, 408, 72, "(4) 表征空间逐块平均 L2 损失", [
            ("L = (1 / MK_td) · ‖ŝ_y − sg(s_y)‖₂²", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="target", fill=C_GREEN_LT, top_bar=False),
        pill(260, 660, 680, 32, "反向传播更新 (θ, φ)  →  EMA 同步更新目标编码器：θ̄ ← m·θ̄ + (1 − m)·θ", C_GREEN, font_size=11.5),
    ])
    render_page("fig8_1_ijepa_arch", "图 8-1", "I-JEPA 完整架构与 M = 4 并行目标预测流程",
                "目标编码器全图语境化编码一次，预测器按 4 组目标掩码位置并行预测表征切片。",
                "第三部分 从图像到视频 · 第 8 章 I-JEPA：图像中的表征预测", "8-1", body)


def fig8_2():
    """图 8-2: 方案 A（局部切片目标）vs. 方案 B（全图语境化目标）对比."""
    body = "\n".join([
        # Panel A: Wrong
        panel(44, 146, 534, 540, "方案 A：局部切片目标（错误设计）", C_RED, C_RED_LT),
        card(82, 198, 458, 96, "步骤 1：仅裁剪目标块 B_m", [
            "只把目标块 B_m 单独输入目标编码器 f_θ̄",
            "丢失周围全部场景上下文信息",
        ], color=C_RED, icon_name="pixel"),
        arrow(311, 294, 311, 340, C_RED, 2.5),
        card(82, 348, 458, 108, "步骤 2：缺乏全局注意力交互", [
            "f_θ̄ 看不到狗头、狗腿和草地",
            ("只能把 B_m 编码为“黑白斑点纹理”", C_RED, "700"),
        ], color=C_AMBER, icon_name="noise"),
        arrow(311, 456, 311, 502, C_RED, 2.5),
        card(82, 510, 458, 118, "结果：上下文被迫拟合低级纹理", [
            "无法涌现物体级高层语义概念，",
            "线性探测与迁移性能显著退化。",
        ], color=C_RED, icon_name="cross", fill=C_WHITE),
        # Panel B: Correct (I-JEPA)
        panel(622, 146, 534, 540, "方案 B：全图语境化目标（I-JEPA 设计）", C_GREEN, C_GREEN_LT),
        card(660, 198, 458, 96, "步骤 1：完整图像输入目标编码器", [
            "把完整图像 I 全部送入 f_θ̄（如 32 层全局注意力）",
            "前向完成后再按索引切片提取 B_m",
        ], color=C_TEAL, icon_name="image"),
        arrow(889, 294, 889, 340, C_GREEN, 2.5),
        card(660, 348, 458, 108, "步骤 2：充分的全局语义交互", [
            "每个图块都与狗头、四肢、草地充分交互",
            ("B_m 位置编码为“斑点狗的背部躯干”", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="eye"),
        arrow(889, 456, 889, 502, C_GREEN, 2.5),
        card(660, 510, 458, 118, "结果：涌现跨部件物体级高层语义", [
            "上下文编码器必须学会跨部位推理，",
            "冻结特征即可获得极强分类与定位能力。",
        ], color=C_GREEN, icon_name="check", fill=C_WHITE),
    ])
    render_page("fig8_2_contextual_target", "图 8-2", "局部切片目标与全图语境化目标的机制对比",
                "先对完整图像做全局注意力再切片，是 I-JEPA 学到物体级语义而非局部纹理的关键设计。",
                "第三部分 从图像到视频 · 第 8 章 I-JEPA：图像中的表征预测", "8-2", body)


def fig8_3():
    """图 8-3: 冻结线性探测准确率随 Transformer 层深变化趋势（I-JEPA vs MAE）."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        f'<rect x="134" y="172" width="926" height="440" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        # Gridlines
        f'<g stroke="{C_GRID}" stroke-width="1" stroke-dasharray="4 4">'
        + "".join(f'<line x1="134" y1="{y}" x2="1060" y2="{y}"/>' for y in [250, 350, 450, 550])
        + '</g>',
        arrow(134, 612, 134, 162, C_TEXT, 2.5),
        arrow(134, 612, 1084, 612, C_TEXT, 2.5),
        f'<text x="152" y="190" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_TEXT}">冻结线性探测准确率（示意趋势）</text>',
        f'<text x="1044" y="654" text-anchor="end" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">Transformer 层深（Layer 1 → 32）</text>',
        # Y labels
        f'<text x="118" y="254" text-anchor="end" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">80%</text>',
        f'<text x="118" y="354" text-anchor="end" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">70%</text>',
        f'<text x="118" y="454" text-anchor="end" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">60%</text>',
        f'<text x="118" y="554" text-anchor="end" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">50%</text>',
        # X labels
        f'<text x="270" y="636" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">浅层（边缘）</text>',
        f'<text x="580" y="636" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">中层（部件）</text>',
        f'<text x="890" y="636" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">深层（物体语义）</text>',
        # I-JEPA curve
        f'<path d="M 164 560 C 310 512, 480 412, 680 302 C 800 248, 910 232, 994 238" fill="none" stroke="{C_GREEN}" stroke-width="4" stroke-linecap="round"/>',
        f'<circle cx="994" cy="238" r="8" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        # MAE curve (peaks mid-late, drops at final layers due to pixel reconstruction)
        f'<path d="M 164 568 C 320 536, 520 462, 740 368 C 820 342, 870 338, 910 344 C 950 352, 976 376, 994 404" fill="none" stroke="{C_AMBER}" stroke-width="3.4" stroke-dasharray="8 5" stroke-linecap="round"/>',
        f'<circle cx="910" cy="344" r="7.5" fill="{C_AMBER}" stroke="{C_WHITE}" stroke-width="2"/>',
        card(610, 200, 326, 74, "I-JEPA（顶层直达语义峰值）", [
            "表征预测无像素包袱，深层持续升华语义",
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT, top_bar=False, line_size=11.5),
        card(644, 412, 376, 86, "MAE（末层受像素重构拖累）", [
            "峰值偏中后层，最顶层被迫保留高频",
            "像素纹理与亮度信息以伺候像素解码器。",
        ], color=C_AMBER, icon_name="warn", fill=C_AMBER_LT, top_bar=False, line_size=11.5),
    ])
    render_page("fig8_3_layer_probe_curve", "图 8-3", "冻结线性探测准确率随 Transformer 层深的变化趋势",
                "I-JEPA 在顶层直达语义峰值；像素级 MAE 末层受重构目标牵制，最佳语义特征停留在中后层。",
                "第三部分 从图像到视频 · 第 8 章 I-JEPA：图像中的表征预测", "8-3", body)


def fig8_4():
    """图 8-4: 各主流范式达到同等强语义表征所需的相对 GPU 算力开销示意."""
    bars = [
        ("I-JEPA", "ViT-H/14, 300 ep", 0.32, "&lt; 1,200 A100 GPU-hours（16 卡 &lt; 72h）", C_GREEN, "rocket"),
        ("iBOT", "ViT-S/16, 多视图", 0.44, "小模型总耗时竟高于 Huge 规模 I-JEPA", C_PURPLE, "dual"),
        ("MAE", "ViT-H/14, 1600 ep", 0.80, "&gt; 2.5× 耗时于 I-JEPA ViT-H/14", C_AMBER, "pixel"),
        ("data2vec", "ViT-L/16, 1600 ep", 0.90, "全图前向 + 长训练轮次，开销高数倍", C_RED, "clock"),
    ]
    parts = [
        f'<rect x="40" y="136" width="1120" height="552" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        pill(390, 158, 420, 30, "相对 GPU 算力开销（对数尺度参考，越短越高效）", C_TEXT, fill=C_WHITE, text_color=C_TEXT, font_size=12),
    ]
    for i, (name, sub_n, ratio, note, col, ic) in enumerate(bars):
        y = 216 + i * 112
        bw = 620 * ratio
        parts.append(f'<rect x="70" y="{y}" width="1060" height="90" rx="13" fill="{C_WHITE}" stroke="{col}" stroke-width="{"2.2" if i==0 else "1.2"}" filter="url(#shadow-sm)"/>')
        parts.append(icon(ic, 90, y + 29, col, 32))
        parts.append(f'<text x="136" y="{y + 42}" font-family={FONT_SANS} font-size="16" font-weight="700" fill="{col}">{name}</text>')
        parts.append(f'<text x="136" y="{y + 64}" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">{sub_n}</text>')
        # Bar track
        parts.append(f'<rect x="340" y="{y + 24}" width="620" height="24" rx="12" fill="#e2e8f0"/>')
        parts.append(f'<rect x="340" y="{y + 24}" width="{bw:.1f}" height="24" rx="12" fill="{col}"/>')
        parts.append(f'<text x="340" y="{y + 70}" font-family={FONT_SANS} font-size="12" fill="{C_TEXT}">{note}</text>')
    render_page("fig8_4_compute_comparison", "图 8-4", "主流自监督范式达到同等强语义表征的相对 GPU 算力开销",
                "脱离像素重建与多视图增强后，I-JEPA 以更少的训练轮次与总算力达到顶尖语义表征。",
                "第三部分 从图像到视频 · 第 8 章 I-JEPA：图像中的表征预测", "8-4", "\n".join(parts))


def fig9_1():
    """图 9-1: 3D Tubelet 时空切块与 Token 展平流水线."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="568" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(110, 178, 980, 108, "原始视频张量 V : [3, T = 16, H = 224, W = 224]", [
            "连续 16 帧 RGB 视频片段（高时间冗余 + 空间分辨率）",
            ("输入维度高达 3 × 16 × 224 × 224 = 2,408,448 个连续通道值", C_SUB, "400"),
        ], color=C_BLUE, icon_name="video", fill=C_BLUE_LT),
        arrow(600, 286, 600, 342, C_TEAL, 3.0, label="3D Tubelet 投影: Conv3d(kernel=(2, 16, 16), stride=(2, 16, 16))", label_dy=0),
        card(110, 348, 980, 108, "时空特征网格 : [T′ = 8, H′ = 14, W′ = 14, d]", [
            "每 2 个相邻时间帧与 16×16 空间块合并为一个三维时空管块（Tubelet）",
            ("时间步压缩 2×，空间分辨率各压缩 16×", C_TEAL, "700"),
        ], color=C_TEAL, icon_name="cube", fill=C_TEAL_LT),
        arrow(600, 456, 600, 512, C_GREEN, 3.0, label="展平为时空 token 序列 + 叠加 3D 固定正弦位置编码 (t, u, v)", label_dy=0),
        card(110, 518, 980, 118, "完整视频序列 : N = 8 × 14 × 14 = 1,568 个时空 Token", [
            ("输出张量形状：[B, 1568, d]", C_GREEN, "700"),
            "• 在 90% 极高掩码率下，上下文编码器仅处理约 170 个可见 token，算力极大节省！",
        ], color=C_GREEN, icon_name="layers", fill=C_GREEN_LT),
    ])
    render_page("fig9_1_vjepa_tubelet", "图 9-1", "V-JEPA 三维时空管块（Tubelet）投影与序列展平",
                "Conv3d 将连续视频切片为 1,568 个时空 token，叠加 3D 正弦位置编码后送入 ViT。",
                "第三部分 从图像到视频 · 第 9 章 V-JEPA：视频中的时序理解", "9-1", body)


def fig9_2():
    """图 9-2: V-JEPA 时空柱状掩码（~90% 目标 vs ~10% 上下文）."""
    rows = []
    cols = 10
    steps = 6
    cw, ch = 56, 40
    gx, gy = 110, 212
    for t in range(steps):
        y = gy + (steps - 1 - t) * ch
        tlbl = f"t = {t}" if t < 5 else "t = 7"
        rows.append(f'<text x="{gx - 12}" y="{y + 24}" text-anchor="end" font-family={FONT_SANS} font-size="11" fill="{C_SUB}">{tlbl}</text>')
        for c in range(cols):
            vis = (c == 4)
            bg = "#dbeafe" if vis else "#fee2e2"
            fg = C_BLUE if vis else C_RED
            sym = "□" if vis else "■"
            rows.append(
                f'<rect x="{gx + c*cw}" y="{y}" width="{cw-4}" height="{ch-4}" rx="5" fill="{bg}" stroke="{fg}" stroke-width="1"/>'
                f'<text x="{gx + c*cw + 26}" y="{y + 23}" text-anchor="middle" font-family={FONT_SANS} font-size="13" font-weight="700" fill="{fg}">{sym}</text>'
            )
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        arrow(gx - 4, gy + steps*ch + 4, gx - 4, gy - 22, C_TEXT, 2.2),
        f'<text x="{gx + 8}" y="{gy - 22}" font-family={FONT_MIXED} font-size="12" font-weight="700" fill="{C_TEXT}">时间轴 T′（共 8 个时间步）</text>',
        arrow(gx - 4, gy + steps*ch + 4, gx + cols*cw + 16, gy + steps*ch + 4, C_TEXT, 2.2),
        f'<text x="{gx + cols*cw/2}" y="{gy + steps*ch + 32}" text-anchor="middle" font-family={FONT_MIXED} font-size="12" font-weight="700" fill="{C_TEXT}">空间网格 H′ × W′（14 × 14）</text>',
        "".join(rows),
        # Right legend cards
        card(710, 186, 412, 118, "目标编码器 f_θ̄（全局语境）", [
            "浏览完整视频 [B, 1568, d]",
            "输出全局时空语境表征并做 LayerNorm",
            ("■ 贯穿全部 8 帧的目标区（~90%）", C_RED, "700"),
        ], color=C_RED, icon_name="shield"),
        card(710, 326, 412, 118, "上下文编码器 f_θ（极度稀疏）", [
            "仅处理 ~10% 的可见时空管 [B, ~170, d]",
            "单步训练算力开销极低，支持超大模型扩展",
            ("□ 贯穿全部 8 帧的上下文区（~10%）", C_BLUE, "700"),
        ], color=C_BLUE, icon_name="bolt"),
        card(710, 466, 412, 118, "预测器 g_φ（表征对齐）", [
            "接收上下文表征 + 目标 3D 位置编码",
            ("使用 L1 损失在抽象表征空间预测目标", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="predictor"),
    ])
    render_page("fig9_2_vjepa_spacetime_mask", "图 9-2", "V-JEPA 贯穿全部时间步的时空柱状掩码",
                "90% 时空管块被掩盖作为目标，上下文编码器仅处理约 10% 可见时空管，实现高效动态预训练。",
                "第三部分 从图像到视频 · 第 9 章 V-JEPA：视频中的时序理解", "9-2", body)


def fig9_3():
    """图 9-3: 能力维度的“外观—运动”光谱对照（DINOv2 vs V-JEPA）."""
    rows = [
        ("纯静态物体外观", "ImageNet-1K", 86.2, 77.4, "互联网图像多样性远超现有视频集", C_BLUE, "image"),
        ("外观 + 动作混合", "Kinetics-400", 83.4, 81.9, "外观线索与运动线索共同贡献", C_TEAL, "layers"),
        ("纯动态交互与方向", "SSv2", 50.6, 72.2, "依赖内生 3D 时空动力学建模（+21.6%）", C_GREEN, "video"),
    ]
    parts = [
        f'<rect x="40" y="136" width="1120" height="552" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        pill(120, 164, 210, 28, "■ DINOv2（图像自监督）", C_BLUE, font_size=11.5),
        pill(350, 164, 210, 28, "■ V-JEPA（视频自监督）", C_GREEN, font_size=11.5),
    ]
    for i, (task, bench, s_dino, s_vj, note, col, ic) in enumerate(rows):
        y = 216 + i * 150
        parts.append(f'<rect x="68" y="{y}" width="1064" height="126" rx="14" fill="{C_WHITE}" stroke="{col}" stroke-width="{"2.2" if i==2 else "1.3"}" filter="url(#shadow-sm)"/>')
        parts.append(icon(ic, 88, y + 24, col, 30))
        parts.append(f'<text x="130" y="{y + 42}" font-family={FONT_SANS} font-size="15.5" font-weight="700" fill="{col}">{task}</text>')
        parts.append(f'<text x="130" y="{y + 64}" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">代表基准：{bench}</text>')
        parts.append(f'<text x="130" y="{y + 98}" font-family={FONT_SANS} font-size="12" fill="{C_TEXT}">解析：{note}</text>')
        # Bars
        bd = s_dino * 5.0
        bv = s_vj * 5.0
        parts.append(f'<rect x="520" y="{y + 28}" width="500" height="22" rx="11" fill="#e2e8f0"/>')
        parts.append(f'<rect x="520" y="{y + 28}" width="{bd:.1f}" height="22" rx="11" fill="{C_BLUE}"/>')
        parts.append(f'<text x="{528 + bd:.1f}" y="{y + 43}" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_BLUE}">{s_dino:.1f}%</text>')
        parts.append(f'<rect x="520" y="{y + 64}" width="500" height="22" rx="11" fill="#e2e8f0"/>')
        parts.append(f'<rect x="520" y="{y + 64}" width="{bv:.1f}" height="22" rx="11" fill="{C_GREEN}"/>')
        parts.append(f'<text x="{528 + bv:.1f}" y="{y + 79}" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_GREEN}">{s_vj:.1f}%</text>')
    render_page("fig9_3_appearance_motion_spectrum", "图 9-3", "外观—运动能力光谱对照（冻结骨干 + 注意力探针）",
                "图像自监督擅长静态外观；V-JEPA 在强动态交互基准 SSv2 上领先 DINOv2 达 +21.6 个百分点。",
                "第三部分 从图像到视频 · 第 9 章 V-JEPA：视频中的时序理解", "9-3", "\n".join(parts))


def fig10_1():
    """图 10-1: 大规模视频语料库策展四阶段流水线."""
    stages = [
        ("0", "原始多源视频池", ["互联网公开视频 + 教学视频 + 第一视角操作 + 静态图像补充"], C_BLUE, "database"),
        ("1", "阶段 1：基础物理与解码过滤（轻量规则）", [
            "• 剔除损坏流、超低分辨率、极端长宽比与极短片段（< 2 秒）",
            "• 光流 / 帧差运动幅度过滤：淘汰静止幻灯片、黑屏与闪屏",
        ], C_PURPLE, "gear"),
        ("2", "阶段 2：镜头切分（Shot Boundary Detection）", [
            "• 自动切分硬切镜头，保证每个训练片段内部处于单一连续物理时空",
        ], C_TEAL, "video"),
        ("3", "阶段 3：表征聚类与去重均衡（Semantic Clustering & Rebalancing）", [
            "• 轻量视觉编码器提取片段嵌入向量 → 大规模 k-means 层次聚类",
            "• 簇内近似去重（去转载/压缩变体）+ 基于目标分布的簇间均衡重采样",
        ], C_AMBER, "chart"),
        ("4", "阶段 4：高质量策展语料库", [
            ("如 VM22M：2,200 万视频 / 100 万+ 小时高质量物理世界视频", C_GREEN, "700"),
        ], C_GREEN, "check"),
    ]
    parts = [f'<rect x="40" y="130" width="1120" height="584" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>']
    ys = [148, 240, 360, 462, 600]
    hs = [68, 96, 78, 110, 82]
    for (num, title, lines, col, ic), y, h in zip(stages, ys, hs):
        fill = C_GREEN_LT if num == "4" else C_WHITE
        parts.append(card(110, y, 980, h, title, lines, color=col, icon_name=ic, fill=fill, top_bar=(num in ("1","2","3","4"))))
        if num != "4":
            ny = ys[int(num) + 1]
            parts.append(arrow(600, y + h, 600, ny - 4, col, 2.5))
    render_page("fig10_1_video_curation_pipeline", "图 10-1", "大规模视频语料库策展四阶段流水线",
                "从海量多源原始视频到百万小时高质量连续物理语料库（如 VM22M）的自动化清洗流程。",
                "第三部分 从图像到视频 · 第 10 章 更大规模的视频世界模型", "10-1", "\n".join(parts))


def fig10_2():
    """图 10-2: 万亿级 Token 训练系统工程架构（WebDataset + NVDEC + FSDP2）."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(100, 166, 1000, 88, "存储层：WebDataset .tar 顺序分片", [
            "高带宽顺序流式读取，彻底消除百万级小文件元数据寻址开销",
        ], color=C_BLUE, icon_name="database", fill=C_BLUE_LT),
        arrow(600, 254, 600, 296, C_BLUE, 2.8, label="顺序分片流", label_dy=0),
        card(100, 304, 1000, 96, "预处理层：多进程异步缓冲 + NVDEC 硬件视频解码", [
            "提前预取下 2 个批次至锁页主机内存（Pinned Memory）",
            ("通过 non_blocking=True 执行异步 H2D 传输，隐藏 I/O 延迟", C_TEAL, "700"),
        ], color=C_TEAL, icon_name="bolt", fill=C_TEAL_LT),
        arrow(600, 400, 600, 444, C_TEAL, 2.8, label="零等待喂入 GPU 集群", label_dy=0),
        panel(72, 452, 1056, 224, "计算层：FSDP2 分片 ViT-g 集群（BF16 + FlashAttention + 多掩码摊销）", C_GREEN, C_GREEN_LT),
        card(106, 502, 466, 134, "目标分支 [no_grad]：算力摊销", [
            ("1 次全序列前向 → 产出共享目标表征 H_tgt", C_TEAL, "700"),
            "多组上下文掩码复用同一份目标特征，",
            "显著降低巨型模型预训练中的目标编码开销。",
        ], color=C_TEAL, icon_name="shield"),
        arrow(572, 569, 616, 569, C_GREEN, 2.8),
        card(624, 502, 466, 134, "上下文 + 预测器分支：并行稀疏视图", [
            ("并行跑 2~4 组 90% 掩码稀疏视图", C_GREEN, "700"),
            "执行梯度 AllReduce + FP32 主权重更新，",
            "兼顾数值稳定性与极高 GPU 利用率（MFU）。",
        ], color=C_GREEN, icon_name="rocket"),
    ])
    render_page("fig10_2_distributed_training_stack", "图 10-2", "大规模视频世界模型的分布式训练系统栈",
                "WebDataset 顺序存储、NVDEC 异步解码与 FSDP2 多掩码摊销协同，榨干千卡集群算力。",
                "第三部分 从图像到视频 · 第 10 章 更大规模的视频世界模型", "10-2", body)


def fig10_3():
    """图 10-3: 冻结 ViT-g (>1B) 视频编码器的五大通用下游能力."""
    tasks = [
        ("1. 动作分类", "交叉注意力探针\n(Attentive Probe)", "SSv2: 77.3%", C_BLUE, "video"),
        ("2. 动作预判", "编码器 + 预测器\n推演未来表征", "EK-100: 39.7 R@5", C_PURPLE, "clock"),
        ("3. 时空定位", "3D RoI Align\n+ 框内分类", "AVA: 动作框 mAP", C_TEAL, "target"),
        ("4. 视频问答", "MLP / Q-Former\n对齐 8B LLM", "PerceptionTest: 84.0%", C_AMBER, "brain"),
        ("5. 具身控制", "动作条件预测器\n+ 潜空间 MPC", "见第 11 章", C_GREEN, "robot"),
    ]
    parts = [
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(260, 162, 680, 92, "冻结视频编码器 f_θ̄（ViT-g，> 1B 参数）", [
            ("输入视频 V  →  输出稠密时空特征 Z : [B, T′, H′, W′, D]", C_GREEN, "700"),
            "单一骨干无需全参数微调，即可支撑以下五大异构下游任务",
        ], color=C_GREEN, icon_name="cube", fill=C_GREEN_LT),
    ]
    for i, (title, mid, score, col, ic) in enumerate(tasks):
        x = 64 + i * 218
        parts.append(poly_arrow(f"M 600 254 L 600 292 L {x + 100} 292 L {x + 100} 324", col, 2.2))
        parts.append(card(x, 332, 200, 186, title, mid.split("\n"), color=col, icon_name=ic, title_size=13.5, line_size=11.5))
        parts.append(arrow(x + 100, 518, x + 100, 558, col, 2.4))
        parts.append(pill(x + 8, 566, 184, 42, score, col, font_size=11.5))
    render_page("fig10_3_vjepa2_downstream", "图 10-3", "冻结视频编码器（ViT-g >1B）的五大通用下游能力",
                "统一稠密时空表征只需挂载极轻量探针或对齐头，即可跨分类、预判、定位、问答与控制。",
                "第三部分 从图像到视频 · 第 10 章 更大规模的视频世界模型", "10-3", "\n".join(parts))


def fig10_4():
    """图 10-4: 隐空间惊奇度（Violation-of-Expectation）曲线."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        f'<rect x="134" y="172" width="926" height="440" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        # Occlusion shaded band
        f'<rect x="380" y="174" width="320" height="436" fill="{C_AMBER}" fill-opacity="0.08"/>',
        f'<line x1="380" y1="174" x2="380" y2="610" stroke="{C_AMBER}" stroke-width="1.8" stroke-dasharray="6 4"/>',
        f'<line x1="700" y1="174" x2="700" y2="610" stroke="{C_AMBER}" stroke-width="1.8" stroke-dasharray="6 4"/>',
        pill(450, 192, 180, 26, "球位于挡板后（遮挡期）", C_AMBER, font_size=11),
        arrow(134, 612, 134, 162, C_TEXT, 2.5),
        arrow(134, 612, 1084, 612, C_TEXT, 2.5),
        f'<text x="152" y="190" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">隐空间惊奇度 Surprise(t) = ‖ŝ_t − s_t‖₁</text>',
        f'<text x="1044" y="654" text-anchor="end" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_TEXT}">时间步 t</text>',
        f'<text x="380" y="636" text-anchor="middle" font-family={FONT_MATH} font-size="13" fill="{C_AMBER}">t_occ（遮挡开始）</text>',
        f'<text x="700" y="636" text-anchor="middle" font-family={FONT_MATH} font-size="13" fill="{C_AMBER}">t_emerge（重现时刻）</text>',
        # Possible video (flat green)
        f'<path d="M 150 532 L 1030 532" fill="none" stroke="{C_GREEN}" stroke-width="3.6"/>',
        # Impossible video (spikes at t_emerge)
        f'<path d="M 150 526 L 672 526 C 690 526, 704 238, 728 238 C 752 238, 768 518, 800 520 L 1030 520" fill="none" stroke="{C_RED}" stroke-width="4" stroke-linecap="round"/>',
        f'<circle cx="728" cy="238" r="8" fill="{C_RED}" stroke="{C_WHITE}" stroke-width="2"/>',
        card(758, 224, 280, 96, "不可能视频（违背物理）", [
            "球从遮挡后凭空消失",
            ("触发剧烈预测误差峰值！", C_RED, "700"),
        ], color=C_RED, icon_name="warn", fill=C_RED_LT),
        card(758, 424, 280, 82, "可能视频（符合预期）", [
            "球按预期速度滚出挡板",
            ("惊奇度维持极低基线", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="check", fill=C_GREEN_LT),
    ])
    render_page("fig10_4_surprise_voe", "图 10-4", "隐空间惊奇度与物理直觉违背检测（VoE）",
                "当物体违背恒常性凭空消失时，JEPA 在隐空间中立即产生剧烈的预测误差尖峰。",
                "第三部分 从图像到视频 · 第 10 章 更大规模的视频世界模型", "10-4", body)


if __name__ == "__main__":
    for fn in [fig8_1, fig8_2, fig8_3, fig8_4, fig9_1, fig9_2, fig9_3, fig10_1, fig10_2, fig10_3, fig10_4]:
        fn()
