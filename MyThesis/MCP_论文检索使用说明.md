# 论文检索 MCP 使用说明

## 一、当前已配置的 MCP（Cursor 全局）

在 `C:\Users\17602\.cursor\mcp.json` 中已配置以下与论文检索相关的 MCP：

| MCP 名称 | 说明 | 来源 |
|----------|------|------|
| **paper-search-mcp-openai** | 从 arXiv、PubMed、bioRxiv、Google Scholar、Semantic Scholar、IACR 等检索与下载论文 | Smithery |
| **paper-search-mcp-openai-v2** | 同上，支持 CrossRef 等更多源，标准化结果与全文 PDF | Smithery |
| **mcpsemanticscholar** | AI Research Assistant：Semantic Scholar + arXiv，百万级论文检索与引用分析，**无需 API key** | Smithery（刚添加） |

## 二、让 AI 在对话里用上这些 MCP

这些 MCP 已写入配置，但 **当前对话里的 AI 不一定能看到对应工具**（取决于 Cursor 是否把该 MCP 挂到当前会话）。

**建议操作：**

1. **重载 Cursor 窗口**  
   - 按 `Ctrl+Shift+P`，输入 `Reload Window`，回车。  
   - 或关闭 Cursor 后重新打开项目。

2. **新开一个 Chat**  
   - 在重载后的新对话里说：  
     “用论文检索 MCP（或 Paper Search / Semantic Scholar / arXiv）搜一下：**sparse retrieval**、**MIPS**、**RAG** 近三年 CCF-A 会议论文，并给出 BibTeX 或可补充的引用。”  
   - 若该会话已加载上述 MCP，AI 会调用检索工具并返回结果。

3. **若仍没有“搜论文”类工具**  
   - 在 Cursor 设置里查看 **MCP** 或 **Features** 是否启用对应 server。  
   - 或在终端执行：  
     `npx @smithery/cli@latest mcp list`  
     （需先 `npx @smithery/cli@latest auth login`）确认 Smithery 侧是否正常。

## 三、用 Smithery CLI 在终端直接搜论文（可选）

若已登录 Smithery（`smithery auth login`），可在终端用：

```bash
npx @smithery/cli@latest tool find "paper search"
npx @smithery/cli@latest tool call <连接名> <工具名> '<JSON 参数>'
```

具体工具名与参数以 `tool list` / `tool get` 输出为准。

## 四、小结

- **已添加**：`mcpsemanticscholar`（Semantic Scholar + arXiv，无需 API key）已写入 Cursor 的 `mcp.json`。  
- **已有**：`paper-search-mcp-openai`、`paper-search-mcp-openai-v2` 此前已配置。  
- **下一步**：**重载 Cursor 窗口**并**新开一个 Chat**，在新对话里让 AI 用 MCP 检索论文；若新会话仍无“论文检索”类工具，需在 Cursor 设置或 Smithery 侧排查 MCP 加载与认证。
