import logging.config
from pathlib import Path
import os

_logger_single = None

def get_logger():
    global _logger_single
    if _logger_single is not None:
        return _logger_single
    root_path = Path(__file__).parents[1].resolve()
    # 确保 logs 目录存在
    log_dir = root_path / "logs"
    log_dir.mkdir(exist_ok=True)
    conf_path = root_path / "config" / "log_conf.ini"
    # 切换工作目录到 root_path，使相对路径生效
    original_cwd = os.getcwd()
    os.chdir(root_path)
    try:
        logging.config.fileConfig(conf_path)
    finally:
        os.chdir(original_cwd)
    _logger_single = logging.getLogger()
    return _logger_single