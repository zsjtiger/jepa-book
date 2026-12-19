#!/usr/bin/env python3
"""Generate Part 5 SVG figures: Ch11 (11-1..11-3), Ch12 (12-1..12-4), Ch13 (13-1..13-2)."""

from svg_kit import (
    C_BLUE, C_BLUE_LT, C_PURPLE, C_PURPLE_LT, C_TEAL, C_TEAL_LT,
    C_GREEN, C_GREEN_LT, C_AMBER, C_AMBER_LT, C_RED, C_RED_LT,
    C_ORANGE, C_ORANGE_LT, C_TEXT, C_SUB, C_MUTED, C_BORDER, C_GRID, C_BG, C_WHITE,
    FONT_SANS, FONT_MIXED, FONT_MATH,
    icon, panel, card, badge_num, arrow, poly_arrow, pill, render_page,
)


def fig11_1():
    """图 11-1: 潜空间滚动时域规划闭环 (Latent MPC Loop)."""
    body = "\n".join([
        panel(40, 140, 1120, 560, "潜空间滚动时域规划闭环（Latent MPC Loop）", C_GREEN, C_BG),
        # Three input cards on the left
        card(74, 186, 330, 74, "当前观测画面 x_t", ["冻结编码器 E_θ  →  z_t"], color=C_BLUE, icon_name="eye", top_bar=False),
        card(74, 280, 330, 74, "目标参考画面 x_g", ["冻结编码器 E_θ  →  z_g"], color=C_TEAL, icon_name="target", top_bar=False),
        card(74, 374, 330, 74, "机械臂本体状态 s_t", ["关节角 / 末端位姿 / 夹爪"], color=C_PURPLE, icon_name="robot", top_bar=False),
        # Arrows into CEM planner
        poly_arrow("M 404 223 L 456 223 L 456 290 L 494 290", C_BLUE, 2.2),
        arrow(404, 317, 494, 317, C_TEAL, 2.4),
        poly_arrow("M 404 411 L 456 411 L 456 344 L 494 344", C_PURPLE, 2.2),
        # CEM Planner
        card(502, 240, 260, 148, "规划器 (CEM)", [
            "交叉熵法迭代优化：",
            ("• 并行采样 K 条动作序列", C_TEXT, "400"),
            ("  {a^(i)_{t:t+H−1}}", C_PURPLE, "700"),
            "• 筛选低能量精英轨迹",
        ], color=C_PURPLE, icon_name="compass", fill=C_PURPLE_LT),
        # Forward arrow to predictor rollout
        arrow(762, 314, 822, 314, C_PURPLE, 2.6),
        card(830, 240, 294, 148, "预测器 P_φ 批量滚动", [
            "纯潜空间毫秒级前向推演",
            "无需渲染任何高清 RGB 视频",
            ("产出未来表征 ẑ^(i)_{t+H}", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="predictor", fill=C_GREEN_LT),
        # Down arrow to Energy evaluation
        arrow(977, 388, 977, 452, C_GREEN, 2.6),
        card(730, 460, 394, 108, "轨迹能量评估与分布更新", [
            ("E^(i) = ‖ẑ^(i)_{t+H} − z_g‖₁", C_AMBER, "700"),
            "按能量排序 → 更新均值与方差 → 迭代 CEM",
        ], color=C_AMBER, icon_name="energy", fill=C_AMBER_LT),
        # Loop back to CEM
        poly_arrow("M 730 492 L 632 492 L 632 396", C_AMBER, 2.2, dashed=True),
        # Execute first action
        arrow(730, 536, 482, 536, C_GREEN, 2.8, label="取最优序列第 1 步 a*_t"),
        card(74, 482, 400, 108, "真实机器人执行与闭环反馈", [
            "仅下发最优序列的第 1 步动作 a*_t",
            ("获取新观测画面 x_{t+1} → 进入下一步规划", C_BLUE, "700"),
        ], color=C_BLUE, icon_name="robot", fill=C_BLUE_LT),
        # Feedback arrow up to x_t
        poly_arrow("M 74 536 L 54 536 L 54 223 L 66 223", C_BLUE, 2.2, dashed=True),
        pill(340, 628, 520, 34, "核心优势：单步决策无需像素解码，滚动时域规划实时纠偏累积误差", C_GREEN, font_size=11.5),
    ])
    render_page("fig11_1_latent_mpc_loop", "图 11-1", "基于 JEPA 世界模型的潜空间滚动时域规划闭环（MPC）",
                "规划器在潜空间并行推演 K 条候选动作轨迹并评估终态能量，每步仅执行最优首动作并实时重规划。",
                "第四部分 迈向世界模型 · 第 11 章 规划与控制", "11-1", body)


def fig11_2():
    """图 11-2: 动作条件预测器在时间步 k 的多模态输入令牌排布."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        pill(390, 158, 420, 30, "时间步 k 的多模态输入令牌排布（共 2 + N 个 token）", C_TEXT, fill=C_WHITE, text_color=C_TEXT, font_size=12.5),
        # 3 Token group cards
        card(76, 214, 210, 118, "动作 Token", [
            ("Linear(a_k)", C_ORANGE, "700"),
            "+ 1D-RoPE(k)",
        ], color=C_ORANGE, icon_name="bolt", fill=C_ORANGE_LT),
        card(310, 214, 210, 118, "状态 Token", [
            ("Linear(s_k)", C_PURPLE, "700"),
            "+ 1D-RoPE(k)",
        ], color=C_PURPLE, icon_name="robot", fill=C_PURPLE_LT),
        card(544, 214, 580, 118, "视觉图块表征序列（N 个 token）", [
            ("Linear(z_{k,1})  …  Linear(z_{k,N})", C_BLUE, "700"),
            "+ 3D-RoPE(k, u, v)（时空三维旋转位置编码）",
        ], color=C_BLUE, icon_name="image", fill=C_BLUE_LT),
        # Converging arrows to Block-Causal Transformer
        poly_arrow("M 181 332 L 181 370 L 420 370 L 420 398", C_ORANGE, 2.2),
        arrow(415, 332, 460, 398, C_PURPLE, 2.2),
        poly_arrow("M 834 332 L 834 370 L 660 370 L 660 398", C_BLUE, 2.2),
        card(180, 404, 840, 128, "块因果自注意力 Transformer（Block-Causal Mask）", [
            ("• 同一时间步 k 内部：全连接双向可见（动作、状态与所有图块充分交互）", C_TEAL, "700"),
            ("• 跨时间步之间：时间步 k 仅可见 t ≤ k，严格屏蔽未来信息（保证因果性）", C_TEAL, "700"),
            "• 通过轻量注意力层高效融合控制量与稠密视觉表征",
        ], color=C_TEAL, icon_name="layers", fill=C_TEAL_LT),
        arrow(600, 532, 600, 582, C_GREEN, 3.0),
        card(290, 588, 620, 82, "输出下一时间步预测视觉表征  ẑ_{k+1} : [N, d_enc]", [
            "直接送入能量函数评估或自回归喂回作为下一步输入",
        ], color=C_GREEN, icon_name="target", fill=C_GREEN_LT, top_bar=False),
    ])
    render_page("fig11_2_ac_predictor_tokens", "图 11-2", "动作条件预测器的多模态令牌排布与块因果掩码",
                "动作与状态以 1D-RoPE 令牌嵌入，视觉块采用 3D-RoPE，配合块因果掩码实现严格时序推演。",
                "第四部分 迈向世界模型 · 第 11 章 规划与控制", "11-2", body)


def fig11_3():
    """图 11-3: 教师强制 (Teacher Forcing) 与多步自回归滚动 (Rollout) 双分支训练."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(140, 162, 920, 78, "真实视频轨迹编码：z₀, z₁, z₂, z₃（冻结 V-JEPA 2 一次提取，无梯度）", [
            "作为全部未来预测步骤的统一表征监督锚点",
        ], color=C_TEAL, icon_name="video", fill=C_TEAL_LT, top_bar=False),
        poly_arrow("M 420 240 L 420 278 L 310 278 L 310 304", C_BLUE, 2.5),
        poly_arrow("M 780 240 L 780 278 L 890 278 L 890 304", C_GREEN, 2.5),
        # Branch 1: Teacher forcing
        panel(72, 312, 496, 344, "分支 1：教师强制 (Teacher Forcing)", C_BLUE, C_BLUE_LT),
        card(102, 356, 436, 98, "并行单步预测（输入真实状态）", [
            "(z₀, a₀) → ẑ₁   |   (z₁, a₁) → ẑ₂   |   (z₂, a₂) → ẑ₃",
            "无误差累积，训练信号极其稳定高效",
        ], color=C_BLUE, icon_name="bolt"),
        arrow(320, 454, 320, 496, C_BLUE, 2.4),
        card(102, 504, 436, 114, "教师强制损失 L_tf", [
            ("L_tf = mean(|ẑ₁ − z₁| + |ẑ₂ − z₂| + |ẑ₃ − z₃|)", C_BLUE, "700"),
            "奠定精准的单步物理转移模型基础",
        ], color=C_BLUE, icon_name="target"),
        # Branch 2: Rollout
        panel(632, 312, 496, 344, "分支 2：多步自回归滚动 (Rollout, T=2~3)", C_GREEN, C_GREEN_LT),
        card(662, 356, 436, 98, "串行滚动推演（喂回自身预测）", [
            "z₀ → ẑ₁ → 喂回预测 ẑ₂^(roll) → 喂回预测 ẑ₃^(roll)",
            "真实模拟规划时的闭环误差传播过程",
        ], color=C_GREEN, icon_name="curve"),
        arrow(880, 454, 880, 496, C_GREEN, 2.4),
        card(662, 504, 436, 114, "滚动损失 L_roll", [
            ("L_roll = mean(|ẑ₂^(roll) − z₂| + |ẑ₃^(roll) − z₃|)", C_GREEN, "700"),
            "抑制多步推演时的协变量偏移与漂移",
        ], color=C_GREEN, icon_name="shield"),
    ])
    render_page("fig11_3_tf_vs_rollout", "图 11-3", "教师强制与多步自回归滚动双分支训练目标",
                "结合 L_tf 的稳定单步学习与 L_roll 的抗漂移长程优化，显著提升潜空间 MPC 规划成功率。",
                "第四部分 迈向世界模型 · 第 11 章 规划与控制", "11-3", body)


def fig12_1():
    """图 12-1: LeCun 自主机器智能六模块认知架构全景图."""
    body = "\n".join([
        f'<rect x="40" y="130" width="1120" height="584" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        # Configurator top
        card(350, 152, 500, 92, "配置器 (Configurator)", [
            "按当前高层任务动态调制感知、世界模型、",
            "代价函数与行动器的注意力与子目标。",
        ], color=C_PURPLE, icon_name="gear", fill=C_PURPLE_LT),
        poly_arrow("M 480 244 L 480 276 L 210 276 L 210 318", C_PURPLE, 2.2),
        arrow(600, 244, 600, 318, C_PURPLE, 2.4, label="调制信号", label_dy=0),
        poly_arrow("M 720 244 L 720 276 L 990 276 L 990 318", C_PURPLE, 2.2),
        # Middle row: Perception -> World Model -> Cost
        card(74, 326, 272, 118, "感知模块 (Encoder)", [
            "原始感官输入 → 抽象表征",
            ("仅提取任务相关几何与语义", C_BLUE, "700"),
        ], color=C_BLUE, icon_name="eye"),
        arrow(346, 385, 424, 385, C_BLUE, 2.8, label="s_t"),
        card(432, 326, 336, 118, "世界模型 (JEPA)", [
            "在表征空间预测动作后果",
            ("高速多步前向演化 ŝ_{t+k}", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="cube", fill=C_GREEN_LT),
        arrow(768, 385, 846, 385, C_GREEN, 2.8, label="ŝ_{t+k}"),
        card(854, 326, 272, 118, "代价模块 (Cost)", [
            "内禀代价（固定安全/目标）",
            "+ 可学习批评器（预测奖励）",
        ], color=C_AMBER, icon_name="energy", fill=C_AMBER_LT),
        # Bottom row: STM <-> Actor <- Optimizer
        card(74, 526, 272, 118, "短期记忆 (STM)", [
            "持久化场景对象与状态",
            "跨遮挡维持物体恒常性",
        ], color=C_TEAL, icon_name="database"),
        arrow(210, 526, 210, 452, C_TEAL, 2.2, dashed=True),
        arrow(346, 585, 424, 585, C_TEAL, 2.2, dashed=True),
        card(432, 526, 336, 118, "行动器 (Actor)", [
            "输出最优可执行动作序列",
            "候选动作 a_{t:t+H} 喂给世界模型",
        ], color=C_ORANGE, icon_name="robot"),
        arrow(600, 526, 600, 452, C_ORANGE, 2.4, label="候选动作", label_dy=0),
        arrow(990, 444, 990, 518, C_AMBER, 2.6, label="总能量 E", label_dy=0),
        card(854, 526, 272, 118, "规划 / 能量最小化器", [
            "MPC / CEM / 梯度优化",
            "搜索最小代价动作序列",
        ], color=C_RED, icon_name="compass"),
        arrow(854, 585, 776, 585, C_RED, 2.6),
    ])
    render_page("fig12_1_lecun_cognitive_arch", "图 12-1", "自主机器智能的六模块认知架构全景图",
                "以 JEPA 世界模型为核心，通过配置器调制、代价评估与能量最小化实现自主规划。",
                "第四部分 迈向世界模型 · 第 12 章 JEPA 与通用智能", "12-1", body)


def fig12_2():
    """图 12-2: 物理/像素模拟器 vs. 表征世界模型 (JEPA) 对比卡片表."""
    rows = [
        ("核心输出空间", "全分辨率 RGB 像素帧 / 三维网格渲染", "紧致的高层抽象语义表征空间 s_t"),
        ("不可预测细节", "必须强行采样补全（水花、阴影、纹理）", "主动丢弃，仅保留可预测因果骨架"),
        ("规划推演成本", "极高（数秒高清视频动辄分钟级算力）", "极低（单步前向毫秒级，支持百条并发）"),
        ("可微代价评估", "像素 L2 毫无物理意义（错位一像素误差大）", "隐空间距离平滑反映语义与空间接近度"),
        ("核心适用定位", "影视内容创作、合成数据、人类视觉审阅", "实时规划控制、直观物理推理、智能体大脑"),
    ]
    parts = [
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        f'<rect x="66" y="158" width="190" height="42" rx="8" fill="{C_TEXT}"/>',
        f'<text x="161" y="184" text-anchor="middle" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_WHITE}">对比维度</text>',
        f'<rect x="268" y="158" width="424" height="42" rx="8" fill="{C_AMBER}"/>',
        f'<text x="480" y="184" text-anchor="middle" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_WHITE}">物理 / 像素模拟器（Video Gen）</text>',
        f'<rect x="704" y="158" width="430" height="42" rx="8" fill="{C_GREEN}"/>',
        f'<text x="919" y="184" text-anchor="middle" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_WHITE}">表征世界模型（JEPA World Model）</text>',
    ]
    for i, (dim, sim, jepa) in enumerate(rows):
        y = 216 + i * 94
        parts.append(f'<rect x="66" y="{y}" width="190" height="78" rx="10" fill="{C_WHITE}" stroke="{C_BORDER}"/>')
        parts.append(f'<text x="161" y="{y + 44}" text-anchor="middle" font-family={FONT_SANS} font-size="13.5" font-weight="700" fill="{C_TEXT}">{dim}</text>')
        parts.append(f'<rect x="268" y="{y}" width="424" height="78" rx="10" fill="{C_AMBER_LT}" stroke="{C_AMBER}" stroke-opacity="0.45"/>')
        parts.append(f'<text x="480" y="{y + 44}" text-anchor="middle" font-family={FONT_MIXED} font-size="12.5" fill="{C_TEXT}">{sim}</text>')
        parts.append(f'<rect x="704" y="{y}" width="430" height="78" rx="10" fill="{C_GREEN_LT}" stroke="{C_GREEN}" stroke-opacity="0.6"/>')
        parts.append(f'<text x="919" y="{y + 44}" text-anchor="middle" font-family={FONT_MIXED} font-size="12.5" font-weight="700" fill="{C_GREEN}">{jepa}</text>')
    render_page("fig12_2_sim_vs_jepa_wm", "图 12-2", "物理/像素模拟器与表征世界模型（JEPA）对比",
                "二者定位互补：像素生成面向视觉内容创作，JEPA 面向毫秒级物理推理与实时规划。",
                "第四部分 迈向世界模型 · 第 12 章 JEPA 与通用智能", "12-2", "\n".join(parts))


def fig12_3():
    """图 12-3: JEPA 与大语言模型（LLM）的三条融合路径."""
    body = "\n".join([
        # Path A
        panel(40, 140, 1120, 162, "融合路径 A：JEPA 作为 LLM 的“物理视觉皮层”（已由 V-JEPA 2 验证）", C_BLUE, C_BLUE_LT),
        card(74, 188, 250, 82, "冻结 V-JEPA", ["提取稠密时空特征"], color=C_TEAL, icon_name="video", top_bar=False),
        arrow(324, 229, 394, 229, C_TEAL, 2.5),
        card(402, 188, 220, 82, "轻量投影器", ["MLP / Q-Former"], color=C_PURPLE, icon_name="layers", top_bar=False),
        arrow(622, 229, 692, 229, C_PURPLE, 2.5),
        card(700, 188, 240, 82, "大语言模型 LLM", ["对齐视觉词元"], color=C_BLUE, icon_name="brain", top_bar=False),
        arrow(940, 229, 988, 229, C_GREEN, 2.5),
        pill(994, 207, 140, 44, "物理问答 / 解释", C_GREEN, font_size=12),
        # Path B
        panel(40, 330, 1120, 182, "融合路径 B：LLM 作为 JEPA 的“高层任务规划器”（分层具身智能体）", C_PURPLE, C_PURPLE_LT),
        card(74, 384, 220, 92, "用户自然语言指令", ["“清理桌面”"], color=C_BLUE, icon_name="eye", top_bar=False),
        arrow(294, 430, 344, 430, C_PURPLE, 2.5),
        card(352, 384, 230, 92, "LLM 任务分解", ["子目标序列生成"], color=C_PURPLE, icon_name="brain", top_bar=False),
        arrow(582, 430, 632, 430, C_TEAL, 2.5),
        card(640, 384, 250, 92, "语言/视觉子目标", ["1.拿杯 2.擦渍 3.摆键盘"], color=C_TEAL, icon_name="target", top_bar=False),
        arrow(890, 430, 934, 430, C_GREEN, 2.5),
        card(942, 384, 192, 92, "JEPA-AC 规划器", ["低层动作执行"], color=C_GREEN, icon_name="robot", top_bar=False),
        # Path C
        panel(40, 540, 1120, 166, "融合路径 C：双向闭环校验（JEPA 充当 LLM 的“物理现实检验器”）", C_GREEN, C_GREEN_LT),
        card(74, 594, 230, 80, "LLM 提出行动方案", ["候选计划草案"], color=C_PURPLE, icon_name="brain", top_bar=False),
        arrow(304, 634, 364, 634, C_GREEN, 2.5),
        card(372, 594, 260, 80, "JEPA 潜空间预演", ["快速推演物理后果"], color=C_GREEN, icon_name="predictor", top_bar=False),
        arrow(632, 634, 692, 634, C_AMBER, 2.5),
        card(700, 594, 220, 80, "能量 / 碰撞检测", ["是否异常或违背物理"], color=C_AMBER, icon_name="warn", top_bar=False),
        arrow(920, 634, 968, 634, C_GREEN, 2.5),
        pill(974, 612, 160, 44, "通过执行 / 异常重规划", C_RED, font_size=11.5),
        poly_arrow("M 810 674 L 810 694 L 188 694 L 188 680", C_RED, 2.0, dashed=True),
    ])
    render_page("fig12_3_jepa_llm_fusion", "图 12-3", "JEPA 与大语言模型（LLM）的三条核心融合路径",
                "从视觉皮层对齐、分层任务分解到双向物理现实检验，实现符号推理与物理直觉的优势互补。",
                "第四部分 迈向世界模型 · 第 12 章 JEPA 与通用智能", "12-3", body)


def fig12_4():
    """图 12-4: 分层时间抽象 JEPA (Hierarchical JEPA, H-JEPA)."""
    body = "\n".join([
        f'<rect x="40" y="136" width="1120" height="552" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        # Level 2
        panel(72, 174, 1056, 174, "高层抽象 Level 2（慢时间尺度：宏观子目标规划）", C_PURPLE, C_PURPLE_LT),
        card(130, 224, 220, 88, "高层表征 s⁽²⁾_t", ["语义事件与宏观状态"], color=C_PURPLE, icon_name="brain", top_bar=False),
        arrow(350, 268, 796, 268, C_PURPLE, 3.2, label="长时域预测器 P⁽²⁾ ,  Δt = 10s"),
        card(804, 224, 260, 88, "高层预测 ŝ⁽²⁾_{t+10s}", ["确定 10 秒后宏观目标"], color=C_PURPLE, icon_name="target", top_bar=False),
        # Vertical couplings
        arrow(240, 444, 240, 320, C_TEAL, 2.8, label="时间降采样编码", label_dy=0),
        arrow(934, 312, 934, 436, C_AMBER, 2.8, dashed=True, label="高层子目标约束", label_dy=0),
        # Level 1
        panel(72, 404, 1056, 178, "底层细节 Level 1（快时间尺度：高频运动控制）", C_BLUE, C_BLUE_LT),
        card(120, 456, 200, 88, "底层表征 s⁽¹⁾_t", ["精确姿态与速度"], color=C_BLUE, icon_name="eye", top_bar=False),
        arrow(320, 500, 396, 500, C_BLUE, 2.6, label="P⁽¹⁾, Δt=0.5s"),
        card(404, 456, 200, 88, "预测 ŝ⁽¹⁾_{t+0.5s}", ["短时域连续演化"], color=C_BLUE, icon_name="predictor", top_bar=False),
        arrow(604, 500, 816, 500, C_BLUE, 2.6, dashed=True, label="· · · 连续滚动 20 步 · · ·"),
        card(824, 456, 236, 88, "预测 ŝ⁽¹⁾_{t+10s}", ["达成高层子目标约束"], color=C_GREEN, icon_name="check", top_bar=False),
        # Raw input below
        arrow(220, 622, 220, 552, C_TEXT, 2.6),
        pill(100, 626, 240, 36, "高频视觉感官输入 x_t", C_TEXT, fill=C_WHITE, text_color=C_TEXT, font_size=12),
        pill(420, 626, 620, 36, "核心意义：高层跳过繁琐细节直达长程目标，底层专注局部平滑物理执行", C_GREEN, font_size=11.5),
    ])
    render_page("fig12_4_hierarchical_jepa", "图 12-4", "分层时间抽象世界模型（H-JEPA）架构",
                "高层在慢时间尺度（Δt = 10s）规划宏观子目标，底层在快时间尺度（Δt = 0.5s）执行平滑控制。",
                "第四部分 迈向世界模型 · 第 12 章 JEPA 与通用智能", "12-4", body)


def fig13_1():
    """图 13-1: 自动驾驶多模态时空 JEPA 规划流水线."""
    body = "\n".join([
        f'<rect x="40" y="132" width="1120" height="572" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(74, 162, 460, 92, "多视角车载传感器输入", [
            "环视高清相机 + 激光雷达 / 毫米波雷达",
            "融合全天候感知信号",
        ], color=C_BLUE, icon_name="car", fill=C_BLUE_LT),
        arrow(534, 208, 616, 208, C_BLUE, 2.8),
        card(624, 162, 500, 92, "多模态时空 JEPA 编码器 E_θ", [
            ("统一时空潜表征 z_t", C_TEAL, "700"),
            "自动过滤雨雾、光照反射、广告牌纹理干扰",
        ], color=C_TEAL, icon_name="encoder", fill=C_TEAL_LT),
        arrow(874, 254, 874, 306, C_TEAL, 2.6, label="z_t", label_dy=0),
        card(74, 314, 460, 92, "自车候选驾驶轨迹  a_{t:t+H}", [
            "加减速 / 变道 / 转弯等多组候选规划轨迹",
        ], color=C_ORANGE, icon_name="compass", fill=C_ORANGE_LT),
        arrow(534, 360, 616, 360, C_ORANGE, 2.8),
        card(624, 314, 500, 92, "动作条件化交通世界预测器 P_φ", [
            ("并行推演未来 3~5 秒交通流演变 ẑ_{t+1:t+H}", C_PURPLE, "700"),
            "毫秒级评估周围车辆与行人交互响应",
        ], color=C_PURPLE, icon_name="predictor", fill=C_PURPLE_LT),
        poly_arrow("M 874 406 L 874 440 L 390 440 L 390 472", C_RED, 2.4),
        poly_arrow("M 874 406 L 874 440 L 840 440 L 840 472", C_AMBER, 2.4),
        card(160, 480, 410, 92, "碰撞 / 违规能量评估", [
            "高能量惩罚：碰撞风险、压线、闯红灯等",
        ], color=C_RED, icon_name="warn", fill=C_RED_LT),
        card(630, 480, 410, 92, "舒适度与通行效率代价", [
            "平滑加加速度、跟车距离与路径推进速度",
        ], color=C_AMBER, icon_name="chart", fill=C_AMBER_LT),
        poly_arrow("M 365 572 L 365 604 L 540 604 L 540 618", C_GREEN, 2.4),
        poly_arrow("M 835 572 L 835 604 L 660 604 L 660 618", C_GREEN, 2.4),
        pill(380, 624, 440, 42, "输出总能量最低的最优自车安全规划轨迹", C_GREEN, font_size=13),
    ])
    render_page("fig13_1_autonomous_driving", "图 13-1", "多模态时空 JEPA 自动驾驶规划流水线",
                "过滤天气与纹理干扰后，在统一潜空间并行推演 3~5 秒交通流并优化安全与舒适度代价。",
                "第四部分 迈向世界模型 · 第 13 章 未来的应用", "13-1", body)


def fig13_2():
    """图 13-2: 具身机器人分层自主操作架构."""
    body = "\n".join([
        f'<rect x="40" y="130" width="1120" height="584" rx="16" fill="{C_BG}" stroke="{C_BORDER}"/>',
        card(120, 148, 960, 68, "人类自然语言指令", [
            "“把没喝完的咖啡移到微波炉旁，把散落的笔收进笔筒”",
        ], color=C_BLUE, icon_name="eye", fill=C_BLUE_LT, top_bar=False),
        arrow(600, 216, 600, 246, C_BLUE, 2.5),
        card(120, 254, 960, 128, "高层认知层：大语言模型 LLM + 视觉-语言对齐", [
            "• 结合当前冻结 V-JEPA 场景表征，解析指令意图与空间指代",
            ("• Subgoal 1：抓取并平稳移动半满咖啡杯 → 目标潜状态 z_g1（附带倾角约束）", C_PURPLE, "700"),
            ("• Subgoal 2：逐一抓取桌面散落笔杆 → 投入笔筒内部潜状态 z_g2", C_PURPLE, "700"),
        ], color=C_PURPLE, icon_name="brain"),
        arrow(600, 382, 600, 412, C_PURPLE, 2.5),
        card(120, 420, 960, 82, "中层接口：语言到潜空间目标映射 / 能量函数生成器", [
            ("将抽象子目标翻译为 JEPA 表征空间中可微 / 可评估的能量代价 E_k(z, a)", C_TEAL, "700"),
        ], color=C_TEAL, icon_name="energy"),
        arrow(600, 502, 600, 532, C_TEAL, 2.5),
        card(120, 540, 960, 102, "底层执行层：动作条件化 JEPA 世界模型 + 潜空间 MPC", [
            "• 在潜空间高速并行推演机械臂轨迹，避开障碍物并实时监控惊奇度纠偏",
            ("• 子目标达标 → 回报 LLM 切换下一阶段；遇意外阻塞 → 回报重规划", C_GREEN, "700"),
        ], color=C_GREEN, icon_name="robot", fill=C_GREEN_LT),
        arrow(600, 642, 600, 668, C_GREEN, 2.5),
        pill(340, 672, 520, 32, "真实物理环境中的长程、柔性、可纠错自主操作", C_GREEN, font_size=12),
    ])
    render_page("fig13_2_embodied_agent", "图 13-2", "面向长程柔性操作的具身机器人分层架构",
                "LLM 负责语言意图与子目标拆解，JEPA 世界模型与潜空间 MPC 负责物理可行性与实时纠偏。",
                "第四部分 迈向世界模型 · 第 13 章 未来的应用", "13-2", body)


if __name__ == "__main__":
    for fn in [fig11_1, fig11_2, fig11_3, fig12_1, fig12_2, fig12_3, fig12_4, fig13_1, fig13_2]:
        fn()
