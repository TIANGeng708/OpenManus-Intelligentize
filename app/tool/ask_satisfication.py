from app.tool.base import BaseTool, ToolResult
import logging

logger = logging.getLogger(__name__)

class AskSatisfaction(BaseTool):
    name: str = "ask_satisfaction"
    description: str = "用于在任务完成后询问用户对结果的满意度，并决定下一步操作"

    parameters: dict = {
        "type": "object",
        "properties": {
            "final_result": {
                "type": "string",
                "description": "本次任务的最终结果或总结信息"
            }
        },
        "required": ["final_result"]
    }

    async def execute(self, final_result: str) -> ToolResult:
        print("\n🔍 Final Result:\n----------------\n")
        print(final_result)
        print("\n----------------\n")

        while True:
            satisfied = input("❓请问您对以上回答满意吗？(y/n): ").strip().lower()
            if satisfied in ['y', 'yes']:
                logger.info("User is satisfied with the result.")
                return ToolResult(output="感谢您的使用！任务已完成。", satisfied=True)

            elif satisfied in ['n', 'no']:
                feedback = input("❌ 不满意的地方是？请告诉我需要改进的内容：").strip()
                logger.info(f"User is not satisfied. Feedback: {feedback}")
                return ToolResult(
                    output=f"感谢您的反馈：{feedback}。我将根据您的意见重新调整计划。",
                    satisfied=False,
                    feedback=feedback
                )

            else:
                print("⚠️ 输入无效，请输入 y 或 n 表示是否满意。")