import subprocess
import sys

def main():
    # 실행할 메인 파일명 (실제 파일명과 일치하는지 확인하세요)
    target_file = "pjt_GTCOIN.py" 
    
    try:
        print(f"🚀 {target_file} 시스템을 시작합니다...")
        # 스트림릿 실행 (새 브라우저 탭이 열립니다)
        process = subprocess.Popen(["streamlit", "run", target_file])
        
        # 프로세스가 종료될 때까지 대기
        process.wait()
        
    except KeyboardInterrupt:
        # 사용자가 Ctrl + C를 눌렀을 때 실행되는 구간
        print("\n\n👋 시스템을 종료합니다.")
        print("📢 열려 있는 브라우저 탭은 직접 닫아주세요.")
        
        # 실행 중인 스트림릿 프로세스 강제 종료
        if 'process' in locals():
            process.terminate()
        
        sys.exit(0)

if __name__ == "__main__":
    main()