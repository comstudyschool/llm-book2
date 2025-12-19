
def main() :
    print("ch041의 메인입니다!")
    
print("__name__ => ", __name__)

# 외부에서 import 될때 자동 실행 방지용
if __name__ == "__main__" :
    # 함수 호출
    main()
