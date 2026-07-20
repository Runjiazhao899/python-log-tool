import sys
from pathlib import Path

root_path = Path(__file__).parents[1].resolve()
sys.path.insert(0, str(root_path))  # 插入到最前面

from common.log_util import get_logger

if __name__ == "__main__":
    logger = get_logger()
    logger.debug("调试日志")
    logger.info("程序正常启动")
    logger.warning("警告提示")
    logger.error("程序出现异常")
    logger.critical("程序致命错误，即将终止运行")