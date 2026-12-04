# 天问 CI 扇出治理 R1（2026-12-04）

## 正式准入收尾

固定 HEAD bfb9ddd3e3f3ce4228c5819eae6d15772193262e，tree a60f0c8f9bdf5169f13ae1afbb6fbc9012b5c7d6。实际分页285/285独立运行路径均 success，主CI run47226521894 job144682150885 全量6299项（4 skip），651.519秒；连续性 run47226518013 job144682137991，63+21通过、逻辑ledger 7f5a572948985bb2b49aa5b5f6fd323d668b2ff4，4257827字节，19片，60 issues/899 history/1059 checkpoints，byte/object equal。正式1644来源/318片、Matrix222/222、graph819/581、60未决五P0、state1.1628.0、core CLOSED。上一准入的配置wudaitimekeeping已经消费，不再重用旧receipt或再运行旧case；保留固定历史预检提交及精确回执。无临时write权限待撤，当前预检工作流contents:read。当前准入准备器已有旧authority/receipt拒绝机制，不改历史case语义；下一候选单独绑定新checkpoint。

## 实测基线

精确workflow tree b8e794dfa14c65dbd81b09e30643c323dd546d8b，1097个yml，285个push run全部success，逐path核对285/285，812个未触发。完整Git对象身份与运行ID索引见 docs/operations/TIANWEN-CI-FANOUT-BASELINE-R1.json。名称分组仅描述：verify-tianwen 109，verify-batch 104，other-verify 56，probe 2，close 13，other 1；不按前缀认定门禁重要性。已核两例：verify-tianwen-13gg-ncl-form-scope没有路径条件；verify-batch-12gk-exact-head含state文件路径，同时实际执行中央和专题检查。上一轮治理失败的产品R1工作流文本合同必须保留。不得直接删除旧工作流、关停检查、移除测试或改主CI。

## 本轮实际增量

新增只读静态依赖盘点工具及其限定路径CI，固定读取上述历史HEAD的1097个工作流定义，校验全部Git blob，提取实际事件、push paths/paths-ignore、分支、显式命令路径、reusable workflow、条件/矩阵与表达式提示，输出逐条明细和汇总。仅静态线索，无法自动确认脚本传递依赖、动态路径、分支保护、外部任务、产品文本合同或等价门禁；解析错误必须报告并阻塞优化。无执行被审计工作流、无远端写入权限、无生产依赖变更；工具自身新增PyYAML固定版本仅为盘点作业使用，不加入产品依赖。产物短留1天，后续只保留必要汇总、可再生索引。此提交不改变现有1097工作流的触发或门禁；新增盘点工作流使文件总数1098，后续评估合并或退役。

下一步：领取静态盘点结果，针对真实触发类别审查脚本传递依赖与显式合同、分支保护及中央门禁覆盖，选最小一组受控试验；无证据等价则不缩减触发。保留全部未决史料、P0及确定性排盘闭合。未做本地checkout或本地脚本执行，等待新提交CI。
