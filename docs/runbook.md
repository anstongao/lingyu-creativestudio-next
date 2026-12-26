# 操作与验收

## 普通制作

在原有 Project 指令下加同版入口。先确认能读取主创指令、路线及当前页型所需文件。无法读指定版本时，改读同版本的本地合订文件并说明。不要把仓库链接本身视作已加载。公开研究源交 docs/research.md，创意及定位交 examples/campaigns.md。GitHub 只存通用工具和脱敏示例。实际委托、客户联系方式、二维码去向、核查原件及发布记录保存在另一个授权位置。

1. 要求改版时只生成制作单，或让对话自动继续。没有照片时保留可替换的占位图，不重画校园。确认小稿与可用权后再制作单层素材。
2. 图层在同一 sRGB 工作空间准备。封面底图包含已获准的实拍、文字、名次、后襟，完全不透明。原信 PNG 已扁平脱敏、等比预缩放。透明前景同画布，包含侧翼、前襟、装饰和两个原码。把关键行下方的空白也纳入保护行。近边投影不要压住保护行。导出是待审文件。
3. 局改时打开合成台的第二模式。三层同尺寸，纯白区域才用候选稿，纯黑区域保留原图。复核蒙版轮廓是否正确。此工具不保留文件元数据。不要把输出作为法律文件或原件归档。
4. 完成图交给未参与设计的人看。出片记录用“已检查项、证据、失败项、待核项”。未测扫码或缺真实材料不能宣称可发布。默认不外发。

## 命令行可选 · Python 3.9+，仅用标准库

以下从仓库根目录执行。任务目录应位于仓库外。route 的输出仅供文字助手阅读，不能整段发给图像工具。

~~~bash
python3 -B tools/studio.py route cover
python3 -B tools/studio.py route value
python3 -B tools/studio.py check examples/brief.json
python3 -B tools/studio.py init topic
python3 -B -m unittest discover -s tests
~~~

要在已有桌面 Chrome 环境复测合成核心，可选运行下列命令。测试使用临时浏览器配置、合成纯色占位块，不连接个人账号，不需要真实文件。根据本机调整可执行文件路径。

~~~bash
python3 -B tests/check_press.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
~~~

### 本地任务字段

- 用 init 生成空白 JSON 或参考 examples/brief.json。只存无身份的占位文案和事实来源 ID。每张候选稿附相对路径，限同目录或子目录中的静态 SVG 或 PNG。不得打开来源不明的 SVG。每张写清表现机制、视点、主要轮廓、风险和选择。check 不运行自然语言理解，不能防止故意用不同标签描述同一画面。
- stage 为 concept 时，check 会比较三张文件的摘要，校验尺寸和差异字段并返回 proof_hashes。原则上应保留同一组名称和必需事实。它只能检查文件不同，不能证明视觉成功。先真正看完再选 pick。
- 进入 material 时，把相应摘要抄入 selected_proof_hash，确认权限与公开文案后才把 permissions_checked 和 approved_public_copy 改为 true。rank 选 omit 或 verified，后者填写 rank_source。jobs 选 directions、listings 或 fortune。有职位需 job_sources，使用榜单还要 fortune_source 和 group_link。若要用生图，先单独写好 asset_request，检查不含敏感字段后设置 asset_privacy_reviewed。简单关键词检查可能漏掉姓名和地址，必须人工复核。空指令对应直接合成。
- 进入 review 时，proof_png 填同目录下的待审 PNG 路径。通过 python3 tools/studio.py hash 跟文件路径取得摘要，逐项核过再给 reviewed_sha256。checks 中按缺项名称记录对象，如 {"result":"pass","evidence":"本地原信抬头至第三段逐字比对，见核对表 A"}。失败或未测填写 fail 或 untested。每次改稿都更新绑定并重做受影响的检查。程序不读取或认证核对表。
- 样稿检查返回 confirm_sources_and_permissions。素材阶段仅准备 make_one_layer 或 compose_from_originals。只有全部要求已显式记录才返回 human_review。脚本始终不发布。退出 0 表示完成本次结构检查，1 为缺复核记录，2 为任务输入或阶段条件错误。它检查 PNG 容器及 CRC，不能替代解码与观察画面。带透明度、正文、码和隐私由合成台及人工复查。

## 退件与停用

无实物只标构想。缺原信或权限只交待合成稿。有隐私风险不展示问题区域。条件误读、文书伪造、错误排名或错误目标码均单独退回。若新版本影响日常工作，删去 Project 后加的入口并停用同版资料，即可回到原指令。分支与完整提交号由项目持有人在私域维护。
