# 最小場景排成 @ 模組（總則 2.0.3）：人類在 ▶ 呼叫點呼叫 @決策點；@程式 由程式呼叫
def scene_code(sc):
    L = [f"# 世界：{sc['世界']}", f"# 卷：{sc['卷']}", ""]
    for st in sc["站"]:
        name = st["站"].split("：")[-1]
        qs = ", ".join(st["題"])
        L.append(f"{st['@']}" + (f"    # ▶ {st['▶']}" if st["▶"] != "—" else "    # 程式呼叫"))
        L.append(f'def {name}({qs}): return {{"動作": "{st["動作"]}"}}')
        notes = []
        if st.get("介入"): notes.append("介入：" + "、".join(st["介入"]))
        if st.get("備註"): notes.append(st["備註"])
        if notes: L.append("    # " + "；".join(notes))
        L.append("")
    return "\n".join(L).rstrip()
