try:
    import PyPDF2
    import pdfplumber
    from sentence_transformers import SentenceTransformer
    import numpy as np
    
    print("✅ 所有库导入成功！")
    print(f"PyPDF2 版本: {PyPDF2.__version__}")
    print(f"当前工作目录: {__import__('os').getcwd()}")
    
    # 测试你的 MultiPDFProcessor 类
    from your_main_file import MultiPDFProcessor  # 替换为你的实际文件名
    processor = MultiPDFProcessor()
    print("✅ MultiPDFProcessor 初始化成功")
    
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"❌ 其他错误: {e}")
    import traceback
    traceback.print_exc()