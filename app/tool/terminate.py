# from app.tool.base import BaseTool
#
#
# _TERMINATE_DESCRIPTION = """Terminate the interaction when the request is met OR if the assistant cannot proceed further with the task.
# When you have finished all the tasks, call this tool to end the work."""
#
#
# class Terminate(BaseTool):
#     name: str = "terminate"
#     description: str = _TERMINATE_DESCRIPTION
#     parameters: dict = {
#         "type": "object",
#         "properties": {
#             "status": {
#                 "type": "string",
#                 "description": "The finish status of the interaction.",
#                 "enum": ["success", "failure"],
#             }
#         },
#         "required": ["status"],
#     }
#
#     async def execute(self, status: str) -> str:
#         """Finish the current execution"""
#         return f"The interaction has been completed with status: {status}"



from app.tool.base import BaseTool, ToolResult
import logging
from typing import Optional, List, Dict, Union, Literal

logger = logging.getLogger(__name__)


_TERMINATE_DESCRIPTION = """Terminate the interaction when the request is met OR if the assistant cannot proceed further with the task.
When you have finished all the tasks, call this tool to end the work.

Before termination, the agent will ask the user for satisfaction feedback.
If the user is not satisfied, it will return the feedback and NOT terminate,
allowing the agent to re-plan based on the new information."""


class Terminate(BaseTool):
    name: str = "terminate"
    description: str = _TERMINATE_DESCRIPTION
    parameters: dict = {
        "type": "object",
        "properties": {
            "status": {
                "type": "string",
                "description": "The finish status of the interaction.",
                "enum": ["success", "failure"],
            },
            "final_result": {
                "type": "string",
                "description": "The final result or summary provided to the user.",
                "optional": True
            }
        },
        "required": ["status"]
    }

    async def execute(self, status: str, final_result: Optional[str] = None) -> ToolResult:
        """
        Execute the terminate tool. Before terminating, ask the user if they are satisfied.
        If not satisfied, return the feedback and do not terminate.
        """

        # 1. 展示最终结果给用户
        if final_result:
            print("\n🔍 Final Result:\n----------------\n")
            print(final_result)
            print("\n----------------\n")

        # 2. 询问用户满意度
        while True:
            satisfied = input("❓请问您对以上回答满意吗？(y/n): ").strip().lower()
            if satisfied in ['y', 'yes']:
                logger.info("User confirmed satisfaction. Terminating.")
                return ToolResult(output="感谢您的使用！任务已完成。", status="success")

            elif satisfied in ['n', 'no']:
                feedback = input("❌ 不满意的地方是？请告诉我需要改进的内容：").strip()
                logger.warning(f"User is not satisfied. Feedback: {feedback}")
                return ToolResult(
                    output=f"感谢您的反馈：{feedback}。我将根据您的意见重新调整计划。",
                    satisfied=False,
                    feedback=feedback,
                    status="replan"
                )

            else:
                print("⚠️ 输入无效，请输入 y 或 n 表示是否满意。")
