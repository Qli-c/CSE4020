2021039861 김주호

추가한 전역변수
controlPoints - 소가 클릭된 위치 6개를 저장하는 배열입니다.
animTime -  명세(주석)에서 요구한, 롤러코스터의 운행이 얼마나 경과되었는지를 저장하는 변수입니다.
animStartTime - 명세(주석)에서 요구한, 롤러코스터의 운행이 시작되는 시간을 저장하는 변수입니다.
rotationArr - 소의 회전 방향을 저장하는 4x4 배열입니다.
splineArr - B-spline을 계산하는 4x4 배열입니다.
clickguard - 처음 소를 클릭했을 때 그 지점에 controlPoints가 지정되는 것을 막습니다. 변수의 값이 1일 경우 활성화됩니다.

변경한 함수
display - controlPoints의 배열의 길이가 6미만일 경우 controlPoints의 위치에 소를 그립니다.
배열의 길이가 6일 경우 B-spline을 통해 곡선을 계산하고 이를 splineArr에 저장합니다. 
그 후, 소의 법선 방향 벡터를 통해 소의 회전 방향을 계산하고 이를 rotationArr에 저장합니다.
마지막으로 splineArr과 rotationArr을 통해 소를 그립니다.
시간이 18이상(3바퀴를 다 돌았을 경우)일 경우 controlPoints와 clickguard를 초기화합니다.

onMouseDrag - else문의 내용을 많이 참고했습니다. 바닥과 수직인 평면을 통해 currentPos의 y좌표만 변경하도록 만들었습니다.

onMouseButton - 클릭을 했을 경우 소의 위치를 배열에 저장합니다. 여기서 clickguard를 통해 첫 번째 클릭은 위치를 저장하지 않도록 조정합니다.
또한, 이번 클릭이 6번째 위치 지정이었을 경우 animStartTime을 저장합니다.