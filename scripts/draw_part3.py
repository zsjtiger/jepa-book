#!/usr/bin/env python3
"""Generate Part 3 SVG figures: Ch6 (6-1..6-5) and Ch7 (7-1..7-3)."""

from svg_kit import (
    C_BLUE, C_BLUE_LT, C_PURPLE, C_PURPLE_LT, C_TEAL, C_TEAL_LT,
    C_GREEN, C_GREEN_LT, C_AMBER, C_AMBER_LT, C_RED, C_RED_LT,
    C_ORANGE, C_ORANGE_LT, C_TEXT, C_SUB, C_MUTED, C_BORDER, C_GRID, C_BG, C_WHITE,
    FONT_SANS, FONT_MIXED, FONT_MATH,
    icon, panel, card, badge_num, arrow, poly_arrow, pill, render_page,
)


def fig6_1():
    """图 6-1: I-JEPA 多块空间掩码（14×14 图块网格）示意."""
    cell = 34
    gx, gy = 70, 174
    grid_rows = []
    # Exact 14x14 layout matching Ch6 text
    for r in range(14):
        for c in range(14):
            val = "C"
            if c == 0:
                val = "."
            if 1 <= r <= 5 and 3 <= c <= 7:
                val = "T1"
            if 3 <= r <= 8 and 9 <= c <= 11:
                val = "T2"
            if 7 <= r <= 11 and 2 <= c <= 6:
                val = "T3"
            if 9 <= r <= 12 and 4 <= c <= 8:
                val = "T4"
            col_map = {
                ".": ("#e2e8f0", C_MUTED),
                "C": ("#dbeafe", C_BLUE),
                "T1": ("#fef3c7", C_AMBER),
                "T2": ("#ede9fe", C_PURPLE),
                "T3": ("#ccfbf1", C_TEAL),
                "T4": ("#fee2e2", C_RED),
            }
            bg, fg = col_map[val]
            x = gx + c * cell
            y = gy + r * cell
            grid_rows.append(
                f'<rect x="{x}" y="{y}" width="{cell-2}" height="{cell-2}" rx="4" fill="{bg}" stroke="{fg}" stroke-width="0.9" stroke-opacity="0.7"/>'
                f'<text x="{x + (cell-2)/2}" y="{y + (cell-2)/2 + 4}" text-anchor="middle" font-family={FONT_SANS} font-size="10" font-weight="700" fill="{fg}">{val}</text>'
            )
    col_labels = "".join(
        f'<text x="{gx + c*cell + 16}" y="{gy - 8}" text-anchor="middle" font-family={FONT_SANS} font-size="10" fill="{C_SUB}">{c}</text>'
        for c in range(14)
    )
    row_labels = "".join(
        f'<text x="{gx - 12}" y="{gy + r*cell + 20}" text-anchor="end" font-family={FONT_SANS} font-size="10" fill="{C_SUB}">{r}</text>'
        for r in range(14)
    )
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        col_labels, row_labels, "".join(grid_rows),
        # Right legend & summary cards
        card(586, 174, 536, 118, "多块采样策略（I-JEPA）", [
            "• 原始上下文块 B̃_x 覆盖 [0..13, 1..13]",
            "• 目标块 T1..T4：连续语义块（如头部/躯干），允许重叠",
            ("• 严格保证：B_x ∩ (⋃_k B_y^(k)) = ∅（零信息泄露）", C_GREEN, "700"),
        ], color=C_BLUE, icon_name="masked"),
        card(586, 316, 536, 118, "平均覆盖统计（14×14 = 196 块）", [
            ("• 净可见上下文 B_x ：平均保留约 45.8% 图块", C_BLUE, "700"),
            ("• 4 个目标块并集 ：平均覆盖约 48.0% 图块", C_AMBER, "700"),
            "• 丢弃边角区 (.) ：不进入编码器与损失",
        ], color=C_TEAL, icon_name="chart"),
        # Color legend pills
        f'<rect x="586" y="458" width="536" height="190" rx="14" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        f'<text x="610" y="490" font-family={FONT_SANS} font-size="14" font-weight="700" fill="{C_TEXT}">图例说明</text>',
        pill(610, 510, 150, 32, "C  净可见上下文", C_BLUE),
        pill(778, 510, 150, 32, ".  丢弃边角区域", C_SUB),
        pill(610, 558, 120, 32, "T1 目标块 1", C_AMBER),
        pill(742, 558, 120, 32, "T2 目标块 2", C_PURPLE),
        pill(874, 558, 120, 32, "T3 目标块 3", C_TEAL),
        pill(610, 602, 120, 32, "T4 目标块 4", C_RED),
    ])
    render_page("fig6_1_multiblock_grid", "图 6-1", "I-JEPA 多块空间掩码（14×14 图块网格）示意",
                "从大面积上下文块中精确扣除所有目标块区域，防止局部边界复制并迫使模型进行语义推理。",
                "第二部分 JEPA 的核心设计 · 第 6 章 掩码预测策略", "6-1", body)


def fig6_2():
    """图 6-2: Mini-batch 零填充批处理掩码对齐流水线."""
    body = "\n".join([
        f'<rect x="40" y="136" width="1120" height="556" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(370, 166, 460, 88, "Mini-batch 输入（B 张图像，每张 N = 196 块）", [
            "并行批处理必须保证 batch 内所有样本 token 长度一致",
        ], color=C_BLUE, icon_name="layers", fill=C_BLUE_LT),
        poly_arrow("M 500 254 L 500 286 L 300 286 L 300 322", C_AMBER, 2.6),
        poly_arrow("M 700 254 L 700 286 L 860 286 L 860 322", C_GREEN, 2.6),
        # Left branch: targets
        card(74, 330, 452, 118, "分支 1：共享目标块尺寸 (h_t, w_t)", [
            "各图像独立采样目标块左上角起点坐标",
            ("天然等长：无需裁剪或补零即可拼接批次", C_AMBER, "700"),
        ], color=C_AMBER, icon_name="target"),
        arrow(300, 448, 300, 496, C_AMBER, 2.6),
        card(74, 504, 452, 118, "输出 masks_pred（零填充）", [
            ("M 个张量，每个形状为 [B, K_t]", C_AMBER, "700"),
            "直接送入预测器并行执行 M 组目标块预测",
        ], color=C_AMBER, icon_name="check", fill=C_AMBER_LT),
        # Right branch: context
        card(614, 330, 492, 118, "分支 2：共享上下文尺寸 (h_c, w_c)", [
            "各图各自剔除与目标块重叠的图块区域",
            ("剩余长度 K_c^(b) 各不相同，需对齐最小长度", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="masked"),
        arrow(860, 448, 860, 496, C_GREEN, 2.6, label="取 K_c* = min_b K_c^(b)", label_dy=0),
        card(614, 504, 492, 118, "输出 masks_enc（随机对齐截断，零填充）", [
            ("形状统一为 [B, K_c*]（无浪费计算）", C_GREEN, "700"),
            "避免使用 [PAD] 占位符参与自注意力运算",
        ], color=C_GREEN, icon_name="bolt", fill=C_GREEN_LT),
    ])
    render_page("fig6_2_batch_mask_pipeline", "图 6-2", "Mini-batch 零填充掩码对齐流水线",
                "目标块通过共享尺寸天然等长；上下文块按批内最小剩余长度随机截断对齐，消除 padding 开销。",
                "第二部分 JEPA 的核心设计 · 第 6 章 掩码预测策略", "6-2", body)


def fig6_3():
    """图 6-3: 三维时空管块掩码（Tube Masking）几何示意."""
    def frame_grid(x, y, label):
        cells = []
        cw = 28
        for r in range(5):
            for c in range(7):
                masked = (1 <= r <= 3 and 1 <= c <= 4)
                bg = "#fee2e2" if masked else "#dbeafe"
                fg = C_RED if masked else C_BLUE
                txt = "■" if masked else "C"
                cells.append(
                    f'<rect x="{x + 16 + c*cw}" y="{y + 44 + r*cw}" width="{cw-3}" height="{cw-3}" rx="4" fill="{bg}" stroke="{fg}" stroke-width="0.9"/>'
                    f'<text x="{x + 16 + c*cw + 12}" y="{y + 44 + r*cw + 17}" text-anchor="middle" font-family={FONT_SANS} font-size="11" font-weight="700" fill="{fg}">{txt}</text>'
                )
        return (
            f'<g filter="url(#shadow-sm)">'
            f'<rect x="{x}" y="{y}" width="228" height="202" rx="13" fill="{C_WHITE}" stroke="{C_BORDER}" stroke-width="1.4"/>'
            f'<text x="{x + 114}" y="{y + 28}" text-anchor="middle" font-family={FONT_MIXED} font-size="13" font-weight="700" fill="{C_TEAL}">{label}</text>'
            + "".join(cells)
            + '</g>'
        )

    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        pill(440, 154, 320, 30, "时间轴 t（空间掩码沿时间贯穿全片）", C_TEAL, font_size=12),
        frame_grid(74, 210, "t = 0（第 1–2 帧）"),
        arrow(304, 311, 356, 311, C_TEAL, 2.8),
        frame_grid(364, 210, "t = 1（第 3–4 帧）"),
        arrow(594, 311, 646, 311, C_TEAL, 2.8, label="···"),
        frame_grid(654, 210, "t = 2（第 5–6 帧）"),
        arrow(884, 311, 908, 311, C_TEAL, 2.8),
        frame_grid(914, 210, "t = 7（第 15–16 帧）"),
        # Bottom explanation cards
        card(74, 456, 330, 156, "1. 同步时空柱遮挡", [
            "同一空间坐标 (r, c) 在全视频",
            "所有时间步均被同步遮挡 (■)",
            ("形成贯穿时间轴的“空洞管道”", C_RED, "700"),
        ], color=C_RED, icon_name="masked"),
        card(436, 456, 330, 156, "2. 封死静态复制捷径", [
            "彻底杜绝模型“从相邻帧同一",
            "位置抄袭静态像素”的作弊行为",
            ("杜绝低成本局部插值解", C_AMBER, "700"),
        ], color=C_AMBER, icon_name="lock"),
        card(798, 456, 330, 156, "3. 逼出三维动力学理解", [
            "唯有物体跨越掩码边界运动时，",
            "模型必须推断其速度、方向与轨迹",
            ("涌现真正的时空物理表征", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="video"),
        pill(310, 636, 580, 32, "V-JEPA 典型配置：空间管块贯穿全部 8 个时间步，总掩码率高达 ~90%", C_TEAL, font_size=12),
    ])
    render_page("fig6_3_tube_masking", "图 6-3", "三维时空管块掩码（Tube Masking）几何示意",
                "将空间掩码沿时间轴同步贯穿全片，封死跨帧像素复制捷径，迫使模型学习运动与动力学。",
                "第二部分 JEPA 的核心设计 · 第 6 章 掩码预测策略", "6-3", body)


def fig6_4():
    """图 6-4: 掩码比例 p 对下游语义质量与不同模型规模最优点的倒 U 型影响."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        f'<rect x="130" y="172" width="930" height="440" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        # Gold semantic zone shading
        f'<rect x="440" y="174" width="420" height="436" fill="{C_GREEN}" fill-opacity="0.07"/>',
        pill(570, 188, 160, 26, "语义黄金区", C_GREEN, font_size=11.5),
        # Axes
        arrow(130, 612, 130, 162, C_TEXT, 2.5),
        arrow(130, 612, 1084, 612, C_TEXT, 2.5),
        f'<text x="148" y="190" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_TEXT}">下游冻结特征语义质量</text>',
        f'<text x="1044" y="652" text-anchor="end" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">掩码比例 p</text>',
        # X ticks
        f'<text x="210" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.1</text>',
        f'<text x="440" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.4</text>',
        f'<text x="860" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.85</text>',
        f'<text x="1010" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.98</text>',
        # Region labels at bottom
        f'<text x="290" y="592" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_AMBER}">欠挑战区（局部插值）</text>',
        f'<text x="945" y="592" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_RED}">崩溃区（信息过少）</text>',
        # Large model curve (ViT-H / ViT-G)
        f'<path d="M 180 540 C 310 420, 560 242, 760 242 C 890 242, 960 390, 1020 538" fill="none" stroke="{C_GREEN}" stroke-width="4" stroke-linecap="round"/>',
        f'<circle cx="760" cy="242" r="8" fill="{C_GREEN}" stroke="{C_WHITE}" stroke-width="2"/>',
        # Small model curve (ViT-S / ViT-B)
        f'<path d="M 180 548 C 290 465, 450 328, 600 328 C 740 328, 860 440, 960 562" fill="none" stroke="{C_BLUE}" stroke-width="3.2" stroke-dasharray="8 5" stroke-linecap="round"/>',
        f'<circle cx="600" cy="328" r="7" fill="{C_BLUE}" stroke="{C_WHITE}" stroke-width="2"/>',
        # Legend cards
        card(740, 276, 290, 88, "大模型 (ViT-H / ViT-G)", [
            "长程推理容量强，最优点 p* 偏高",
            ("可承受更高掩码率提取高层语义", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="rocket", fill=C_GREEN_LT),
        card(192, 266, 286, 88, "小模型 (ViT-S / ViT-B)", [
            "上下文提取能力较弱，",
            ("过高掩码比例 p 易导致性能下滑", C_BLUE, "700"),
        ], color=C_BLUE, icon_name="gear", fill=C_BLUE_LT),
    ])
    render_page("fig6_4_mask_ratio_scaling", "图 6-4", "掩码比例 p 对下游语义质量与模型规模最优点的倒 U 型影响",
                "模型容量越大，可承受的最佳掩码比例 p* 越高；过低退化为插值，过高陷入崩溃。",
                "第二部分 JEPA 的核心设计 · 第 6 章 掩码预测策略", "6-4", body)


def fig6_5():
    """图 6-5: 图像与视频的黄金掩码相区对照."""
    body = "\n".join([
        f'<rect x="60" y="132" width="1080" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        f'<rect x="130" y="172" width="930" height="440" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>',
        # Phase bands
        f'<rect x="130" y="174" width="380" height="436" fill="{C_AMBER}" fill-opacity="0.06"/>',
        f'<rect x="510" y="174" width="300" height="436" fill="{C_BLUE}" fill-opacity="0.07"/>',
        f'<rect x="810" y="174" width="140" height="436" fill="{C_TEAL}" fill-opacity="0.11"/>',
        f'<rect x="950" y="174" width="110" height="436" fill="{C_RED}" fill-opacity="0.06"/>',
        # Axes
        arrow(130, 612, 130, 162, C_TEXT, 2.5),
        arrow(130, 612, 1084, 612, C_TEXT, 2.5),
        f'<text x="148" y="190" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_TEXT}">下游语义质量 / 有效互信息增益</text>',
        f'<text x="1044" y="652" text-anchor="end" font-family={FONT_MIXED} font-size="13.5" font-weight="700" fill="{C_TEXT}">掩码比例 r</text>',
        f'<text x="130" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.0</text>',
        f'<text x="510" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.5</text>',
        f'<text x="880" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">0.9</text>',
        f'<text x="1048" y="634" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">1.0</text>',
        # Curve
        f'<path d="M 145 556 C 280 512, 460 368, 660 264 C 790 218, 880 226, 940 318 C 990 398, 1020 500, 1046 568" fill="none" stroke="{C_TEAL}" stroke-width="4" stroke-linecap="round"/>',
        # Labels
        card(164, 240, 260, 88, "局部插值区", [
            "上下文过多，靠纹理拷贝即可作弊",
            ("语义互信息增益极低", C_AMBER, "700"),
        ], color=C_AMBER, icon_name="pixel", fill=C_WHITE),
        card(528, 342, 260, 88, "图像黄金相区", [
            ("推荐掩码率：50% ~ 85%", C_BLUE, "700"),
            "I-JEPA 跨部件物体语义推理",
        ], color=C_BLUE, icon_name="image", fill=C_WHITE),
        card(748, 460, 210, 88, "视频黄金相区", [
            ("推荐掩码率：85% ~ 92%", C_TEAL, "700"),
            "高时间冗余，需更高掩码",
        ], color=C_TEAL, icon_name="video", fill=C_WHITE),
        pill(896, 200, 152, 28, "高熵幻觉区（均值）", C_RED, font_size=11),
    ])
    render_page("fig6_5_mask_phase_diagram", "图 6-5", "图像与视频掩码预测的黄金相区对照",
                "视频具备极高的时间帧间冗余，其语义推理黄金相区（85%~92%）显著高于静态图像（50%~85%）。",
                "第二部分 JEPA 的核心设计 · 第 6 章 掩码预测策略", "6-5", body)


def fig7_1():
    """图 7-1: 三种 Transformer 注意力掩码结构对比."""
    def mat_card(x, y, title, sub_t, foot, pattern, color, ic):
        cells = []
        cs = 46
        mx, my = x + 78, y + 124
        row_labels = ["Ctx", "Ctx", "M1", "M2"] if "JEPA" in title else ["t₁", "t₂", "t₃", "t₄"]
        for r in range(4):
            cells.append(f'<text x="{mx - 12}" y="{my + r*cs + 27}" text-anchor="end" font-family={FONT_MIXED} font-size="11" fill="{C_SUB}">{row_labels[r]}</text>')
            for c in range(4):
                on = pattern[r][c]
                bg = color if on else "#f1f5f9"
                op = "0.85" if on else "1"
                cells.append(f'<rect x="{mx + c*cs}" y="{my + r*cs}" width="{cs-6}" height="{cs-6}" rx="6" fill="{bg}" opacity="{op}" stroke="{color if on else C_BORDER}" stroke-width="1"/>')
        return (
            f'<g filter="url(#shadow-sm)">'
            f'<rect x="{x}" y="{y}" width="346" height="460" rx="15" fill="{C_WHITE}" stroke="{color}" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="346" height="7" rx="3.5" fill="{color}"/>'
            + icon(ic, x + 18, y + 24, color, 28)
            + f'<text x="{x + 56}" y="{y + 44}" font-family={FONT_SANS} font-size="15" font-weight="700" fill="{color}">{title}</text>'
            + f'<text x="{x + 173}" y="{y + 84}" text-anchor="middle" font-family={FONT_SANS} font-size="12" fill="{C_SUB}">{sub_t}</text>'
            + "".join(cells)
            + f'<rect x="{x + 22}" y="{y + 356}" width="302" height="78" rx="10" fill="{C_BG}" stroke="{C_BORDER}"/>'
            + f'<text x="{x + 173}" y="{y + 388}" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_TEXT}">{foot[0]}</text>'
            + f'<text x="{x + 173}" y="{y + 412}" text-anchor="middle" font-family={FONT_SANS} font-size="11.5" fill="{C_SUB}">{foot[1]}</text>'
            + '</g>'
        )

    full = [[1]*4 for _ in range(4)]
    causal = [[1 if c <= r else 0 for c in range(4)] for r in range(4)]
    body = "\n".join([
        mat_card(52, 174, "(a) 仅编码器", "双向全连接注意力", ("无方向偏置", "适合空间并发语义理解"), full, C_BLUE, "encoder"),
        mat_card(427, 174, "(b) 仅解码器", "因果下三角掩码注意力", ("严格时间因果", "适合自回归序列生成"), causal, C_PURPLE, "clock"),
        mat_card(802, 174, "(c) JEPA 预测器", "上下文 + 目标双向联合推理", ("双向空间 / 时空聚合", "推理时丢弃预测器仅留编码器"), full, C_GREEN, "cube"),
    ])
    render_page("fig7_1_attention_patterns", "图 7-1", "三种 Transformer 注意力掩码结构对比",
                "JEPA 编码器与预测器采用双向全连接注意力，实现空间并发感知与上下文-目标联合推理。",
                "第二部分 JEPA 的核心设计 · 第 7 章 JEPA 与 Transformer", "7-1", body)


def fig7_2():
    """图 7-2: 窄瓶颈预测器张量形状与维度变换数据流."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(110, 162, 540, 74, "上下文编码器输出 s_x : [B, K_c, d_enc]", [
            "例如 ViT-H 骨干：d_enc = 1280",
        ], color=C_BLUE, icon_name="encoder", top_bar=False),
        arrow(380, 236, 380, 274, C_BLUE, 2.5, label="Linear(d_enc → d_pred)", label_dy=0),
        card(110, 280, 540, 74, "压缩上下文序列 z_x : [B, K_c, d_pred]", [
            "例如窄瓶颈维度 d_pred = 384（压缩比 3.33×）",
        ], color=C_TEAL, icon_name="bottleneck", top_bar=False),
        # Right input: learnable mask token + pos target
        card(710, 260, 390, 94, "可学习掩码 Token + 目标位置编码", [
            "m_mask : [1, 1, d_pred] 广播至 [B, K_t, d_pred]",
            ("+ pos_target : [B, K_t, d_pred]", C_PURPLE, "700"),
        ], color=C_PURPLE, icon_name="masked", fill=C_PURPLE_LT),
        arrow(380, 354, 380, 392, C_TEAL, 2.5),
        poly_arrow("M 905 354 L 905 418 L 760 418", C_PURPLE, 2.5),
        card(110, 398, 640, 74, "拼接序列 H₀ = Concat([z_x, z_mask], dim=1)", [
            "形状：[B, K_c + K_t, d_pred]",
        ], color=C_PURPLE, icon_name="layers", top_bar=False),
        arrow(430, 472, 430, 510, C_PURPLE, 2.5, label="L_pred 层窄宽度 Transformer (L=6/12, d=384)", label_dy=0),
        card(110, 516, 640, 70, "输出序列 H_L : [B, K_c + K_t, d_pred]", [
            "仅截取后 K_t 个目标位置，经 LayerNorm + Linear(d_pred → d_enc)",
        ], color=C_GREEN, icon_name="predictor", top_bar=False),
        arrow(750, 551, 804, 551, C_GREEN, 2.6),
        card(810, 496, 300, 118, "预测目标表征 ŝ_y", [
            ("[B, K_t, d_enc]", C_GREEN, "700"),
            "恢复至目标编码器维度 1280，",
            "与 sg(s_y) 计算回归损失。",
        ], color=C_GREEN, icon_name="target", fill=C_GREEN_LT),
        pill(290, 628, 620, 32, "设计要旨：预测器必须保持“窄而浅”，迫使高层语义压缩留在上下文编码器中", C_GREEN, font_size=11.5),
    ])
    render_page("fig7_2_predictor_tensor_flow", "图 7-2", "窄瓶颈预测器的张量形状与维度变换数据流",
                "先降维至窄宽度 d_pred = 384 完成掩码预测，再升维回 d_enc = 1280 对齐目标表征。",
                "第二部分 JEPA 的核心设计 · 第 7 章 JEPA 与 Transformer", "7-2", body)


def fig7_3():
    """图 7-3: MAE、BEiT 与 I/V-JEPA 三大掩码范式对比卡片表."""
    headers = ["范式", "输入上下文", "预测目标空间", "目标来源", "主要归纳偏置"]
    col_x = [60, 210, 390, 640, 880]
    col_w = [144, 174, 244, 234, 260]
    rows = [
        ("MAE", "稀疏可见块", "原始像素空间 (ℝ^{P²×3})", "输入图像自身", "精确重构低频 + 高频纹理", C_AMBER, "pixel"),
        ("BEiT", "全图（含 [MASK]）", "离散视觉词表 (1..8192)", "冻结外部 dVAE / CLIP", "受限于外部词表语义上限", C_PURPLE, "database"),
        ("I/V-JEPA", "稀疏可见块", "连续语义表征空间 (ℝ^d)", "在线 EMA 目标编码器", "抛弃像素细节，聚焦高层语义", C_GREEN, "cube"),
    ]
    parts = [f'<rect x="40" y="140" width="1120" height="536" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>']
    for cx, cw, h in zip(col_x, col_w, headers):
        parts.append(f'<rect x="{cx}" y="176" width="{cw}" height="44" rx="8" fill="{C_TEXT}"/>')
        parts.append(f'<text x="{cx + cw/2}" y="203" text-anchor="middle" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_WHITE}">{h}</text>')
    for ri, (name, inp, tgt, src, bias, col, ic) in enumerate(rows):
        y = 242 + ri * 136
        fill = C_GREEN_LT if ri == 2 else C_WHITE
        parts.append(f'<rect x="52" y="{y}" width="1096" height="114" rx="14" fill="{fill}" stroke="{col}" stroke-width="{"2.2" if ri==2 else "1.3"}" filter="url(#shadow-sm)"/>')
        parts.append(f'<rect x="52" y="{y}" width="7" height="114" rx="3.5" fill="{col}"/>')
        parts.append(icon(ic, 70, y + 42, col, 30))
        parts.append(f'<text x="112" y="{y + 63}" font-family={FONT_SANS} font-size="16" font-weight="700" fill="{col}">{name}</text>')
        for cx, cw, txt in zip(col_x[1:], col_w[1:], [inp, tgt, src, bias]):
            parts.append(f'<text x="{cx + cw/2}" y="{y + 62}" text-anchor="middle" font-family={FONT_MIXED} font-size="13" font-weight="{"700" if ri==2 else "400"}" fill="{C_TEXT}">{txt}</text>')
    render_page("fig7_3_mae_beit_jepa", "图 7-3", "MAE、BEiT 与 I/V-JEPA 三大掩码范式全景对照",
                "从像素重构与外部离散词表，走向在线 EMA 连续表征预测。",
                "第二部分 JEPA 的核心设计 · 第 7 章 JEPA 与 Transformer", "7-3", "\n".join(parts))


if __name__ == "__main__":
    for fn in [fig6_1, fig6_2, fig6_3, fig6_4, fig6_5, fig7_1, fig7_2, fig7_3]:
        fn()
