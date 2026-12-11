# 普化 chem9 收帳.R：由觸覺修飾碼印刷版抽出；作答表.csv 由 記帳.py 寫入
library(dplyr)
作答表 <- read.csv("作答表.csv") |> mutate(日期 = as.Date(日期))
# 一列＝一次判斷；只往下加列，不改欄
codebook <- data.frame(
欄位 = c("日期", "題號", "對照", "界線版", "格", "側", "選項",
"對錯", "錯型", "判斷者", "提取方式"),
允許 = c("YYYY-MM-DD", "Q01–Q165；zip 記 A+B", "z01–z16", "1、2、3…（改界線就加一）",
"軸上的一格", "內側／外側", "作答的選項", "TRUE／FALSE",
"對象／手誤", "ChatGPT／Claude／Gemini／我", "落筆／畫面"))
格事實 <- read.csv("格事實.csv")   # 對照、格、捷徑成立：化學事實，一格一列，不分判斷者
回報表 <- data.frame(模組 = character(), 側 = character(), 某人做 = character(),
錯配的小麻煩 = character(), 真理那一半 = character(),
促成版本 = integer())          # 記來源，不把場景文字抄進界線
讀回報 <- function(名) read.csv("回報.csv") |> filter(模組 == 名)
逼真度 <- function(d) mean(d$對錯)   # 寫死的軸上，答對的格子占幾成
覆蓋 <- function(d, 軸) mean(軸 %in% d$格)   # 跳掉的格子現形，和逼真度一起報
fleiss <- function(m) {              # Fleiss' kappa：判斷者幾位都可以
類 <- sort(unique(c(m))); n <- ncol(m)
計 <- t(apply(m, 1, function(r) table(factor(r, levels = 類))))
P_i <- (rowSums(計^2) - n) / (n * (n - 1)); p_j <- colSums(計) / sum(計)
(mean(P_i) - sum(p_j^2)) / (1 - sum(p_j^2)) }
一致度 <- function(d, 欄) {          # 只看最新界線版；每位判斷者只取最新一輪
if (nrow(d) == 0) return(NA)
最新 <- d |> filter(界線版 == max(界線版)) |> group_by(格, 判斷者) |>
slice_max(日期, n = 1, with_ties = FALSE) |> ungroup()
寬 <- tidyr::pivot_wider(最新, id_cols = 格,
names_from = 判斷者, values_from = {{ 欄 }})
m <- as.matrix(寬[, -1]); m <- m[complete.cases(m), , drop = FALSE]
if (nrow(m) < 2 || ncol(m) < 2) return(NA)
fleiss(m) }
z01 <- 作答表 |> filter(對照 == "z01", 格 %in% c("PbCl₄ 4 鍵 0 對", "BrF₃ 3 鍵 2 對", "IF₄⁻ 4 鍵 2 對", "XeF₅⁺ 5 鍵 1 對"))
逼真度(z01); 一致度(z01, 側); 一致度(z01, 錯型)
z02 <- 作答表 |> filter(對照 == "z02", 格 %in% c("BrF₃ 中性", "I₃⁻ 帶 −1", "IF₄⁻ 帶 −1", "XeF₅⁺ 帶 +1"))
逼真度(z02); 一致度(z02, 側); 一致度(z02, 錯型)
z03 <- 作答表 |> filter(對照 == "z03", 格 %in% c("C≡N 的 C", "C=O 的 C", "醇的 O", "胺的 N"))
逼真度(z03); 一致度(z03, 側); 一致度(z03, 錯型)
z04 <- 作答表 |> filter(對照 == "z04", 格 %in% c("全部畫出", "省略 H"))
逼真度(z04); 一致度(z04, 側); 一致度(z04, 錯型)
z05 <- 作答表 |> filter(對照 == "z05", 格 %in% c("H₂ 2 個", "He₂ 4 個", "He₂⁺ 3 個", "H₂⁻ 3 個"))
逼真度(z05); 一致度(z05, 側); 一致度(z05, 錯型)
z06 <- 作答表 |> filter(對照 == "z06", 格 %in% c("C₂", "N₂", "O₂", "F₂"))
逼真度(z06); 一致度(z06, 側); 一致度(z06, 錯型)
z07 <- 作答表 |> filter(對照 == "z07", 格 %in% c("C₂", "N₂", "O₂", "B₂"))
逼真度(z07); 一致度(z07, 側); 一致度(z07, 錯型)
z08 <- 作答表 |> filter(對照 == "z08", 格 %in% c("O₂ 系列", "N₂ 對 C₂", "H₂ 對 N₂"))
逼真度(z08); 一致度(z08, 側); 一致度(z08, 錯型)
z09 <- 作答表 |> filter(對照 == "z09", 格 %in% c("BN 對 C₂", "CN⁻ 對 N₂", "NO⁻ 對 CO", "NO⁻ 對 O₂"))
逼真度(z09); 一致度(z09, 側); 一致度(z09, 錯型)
z10 <- 作答表 |> filter(對照 == "z10", 格 %in% c("平面形狀", "σ 鍵", "π 鍵"))
逼真度(z10); 一致度(z10, 側); 一致度(z10, 錯型)
軸表 <- list(
  z01 = c("PbCl₄ 4 鍵 0 對", "BrF₃ 3 鍵 2 對", "IF₄⁻ 4 鍵 2 對", "XeF₅⁺ 5 鍵 1 對"),
  z02 = c("BrF₃ 中性", "I₃⁻ 帶 −1", "IF₄⁻ 帶 −1", "XeF₅⁺ 帶 +1"),
  z03 = c("C≡N 的 C", "C=O 的 C", "醇的 O", "胺的 N"),
  z04 = c("全部畫出", "省略 H"),
  z05 = c("H₂ 2 個", "He₂ 4 個", "He₂⁺ 3 個", "H₂⁻ 3 個"),
  z06 = c("C₂", "N₂", "O₂", "F₂"),
  z07 = c("C₂", "N₂", "O₂", "B₂"),
  z08 = c("O₂ 系列", "N₂ 對 C₂", "H₂ 對 N₂"),
  z09 = c("BN 對 C₂", "CN⁻ 對 N₂", "NO⁻ 對 CO", "NO⁻ 對 O₂"),
  z10 = c("平面形狀", "σ 鍵", "π 鍵"))
只加格 <- function(舊軸, 新軸) all(舊軸 %in% 新軸)   # 拿掉舊格子就駁回
舊軸表 <- if (file.exists("軸表.rds")) readRDS("軸表.rds") else 軸表
stopifnot(all(mapply(只加格, 舊軸表, 軸表[names(舊軸表)]))); saveRDS(軸表, "軸表.rds")   # 刪格就停
覆蓋表 <- sapply(names(軸表), \(z) 覆蓋(filter(作答表, 對照 == z), 軸表[[z]]))
一致度表 <- sapply(names(軸表), function(z)
一致度(作答表 |> filter(對照 == z), 側))      # 每組對照一個 kappa
sort(一致度表)[1:3]                               # 最模糊的三條界線，下一版先改它們
共識 <- 作答表 |> group_by(對照, 界線版, 格, 判斷者) |>
slice_max(日期, n = 1, with_ties = FALSE) |> group_by(對照, 界線版, 格) |>
summarise(同意 = max(table(側)) / n(),
側 = names(which.max(table(側))), .groups = "drop")
判例 <- 共識 |> filter(同意 > 0.5) |>          # 側未過半數的格不當反例
left_join(格事實, by = c("對照", "格")) |>
mutate(反例 = (側 == "內側") != 捷徑成立)
判例 |> filter(反例) |> count(對照, 界線版, 側)   # 內側＝太寬；外側＝太窄
保留真理 <- function(z, 舊版, 新版) {          # 舊版沒被駁倒的格，新版要判得一樣
舊 <- 判例 |> filter(對照 == z, 界線版 == 舊版, !反例)
新 <- 判例 |> filter(對照 == z, 界線版 == 新版)
共 <- inner_join(舊, 新, by = "格", suffix = c("舊", "新"))
all(共$側舊 == 共$側新) }
版比 <- 作答表 |> split(~ 對照 + 界線版, drop = TRUE) |>
sapply(\(d) 一致度(d, 側))                    # 改版後 kappa 有沒有升
library(ggplot2)
作答表 |> group_by(日期) |> summarise(答對率 = mean(對錯)) |>
ggplot(aes(日期, 答對率)) + geom_line()      # 每一輪刷題，答對率怎麼走
作答表 |> group_by(題號, 錯型) |> summarise(次數 = n())       # 哪幾題老是同一種錯
作答表 |> group_by(提取方式) |> summarise(答對率 = mean(對錯))  # 落筆和畫面，哪個留得住
作答表 |> group_by(對照) |> summarise(逼真度 = mean(對錯))      # 捷徑在各自的軸上有多接近
write.csv(作答表, "作答表.csv", row.names = FALSE)
