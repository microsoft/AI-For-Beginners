# 옵티컬 플로를 이용한 움직임 감지

실습 과제 출처: [AI 초보자를 위한 커리큘럼](https://aka.ms/ai-beginners).

## 과제

다음을 살펴보세요: [이 동영상](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), 여기서 사람의 손바닥은 왼쪽/오른쪽/위쪽/아래쪽으로 움직이며 배경은 고정되어 있습니다.

<img src="../../../../../../translated_images/ko/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

<strong>목표</strong> 는 옵티컬 플로를 사용해 동영상의 어느 부분에 위쪽/아래쪽/왼쪽/오른쪽 움직임이 포함되어 있는지 판단할 수 있게 되는 것입니다.

**도전 목표** 는 실제로 손바닥과/손가락 움직임을 피부색을 이용해 추적하는 것이며, 방법은 [이 블로그 게시물에서](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) 또는 [여기에서 확인할 수 있습니다](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## 시작 노트북

다음 파일을 열어 실습을 시작하세요: [MovementDetection.ipynb](MovementDetection.ipynb)

## 핵심 내용

움직임 감지나 손끝 감지와 같이 비교적 복잡한 작업도 컴퓨터 비전만으로 해결할 수 있는 경우가 있습니다. 따라서 OpenCV와 같은 라이브러리로 무엇을 할 수 있는지 알아두면 매우 유용합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->