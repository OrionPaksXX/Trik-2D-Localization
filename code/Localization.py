# Импрот библиотек
import sys
import time
import random
import math

# Ввод переменной для определния среды (2D/реальный робот)
flagRobots=1
while(flagRobots==1):
  if(brick.keys().isPressed(28)):
    flagRobots=0
    realRobot=1
  elif(brick.keys().isPressed(116)):
    flagRobots=0
    realRobot=0

#Переопределение методов
Wait=script.wait
Calibrate=brick.gyroscope().calibrate
CalibrateSet=brick.gyroscope().setCalibrationValues
Gyroscope=brick.gyroscope().read
Timer=script.timer
MotorL=brick.motor(M3).setPower
MotorR=brick.motor(M4).setPower
EncoderR=brick.encoder(E3).read
EncoderL=brick.encoder(E4).read
ResetR=brick.encoder(E3).reset
ResetL=brick.encoder(E4).reset
MotorLStop=brick.motor(M3).powerOff
MotorRStop=brick.motor(M4).powerOff
sensorA1=brick.sensor(A1).read
sensorA2=brick.sensor(A2).read
sensorD1=brick.sensor(D1).read
sensorA6=brick.sensor(A6).read
addLabel=brick.display().addLabel
redraw=brick.display().redraw
offProgramm=brick.stop
clear=brick.display().clear
drawingText=brick.display().addLabel
drawingLine=brick.display().drawLine
drawingRect=brick.display().drawRect
PainterColor=brick.display().setPainterColor
def battery(): 
  # Ввод проверочной переменной в функцию
  global realRobot
  # Если это реальный робот, то...
  if(realRobot==1):
    # Мы меряем вольтаж
    voltage=brick.battery().readVoltage()
  # Иначе...
  else:
    # Делаем вид что вольтаж у нас постоянный
    voltage=11.0
  # Возвращаем вольтаж
  return voltage
# Переменные
n=0
yawOld=0
angle=0
direction=0
bias=0
mapLocal=[
[8,1,8],
[8,0,8],
[8,8,8]
]
if(realRobot==0):
  mapGlobal = [
				[8, 1, 8, 1, 8, 1, 8, 1, 8, 1, 8, 1, 8, 8, 8, 1, 8],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 8, 1, 0, 1],
				[8, 0, 8, 1, 8, 0, 8, 1, 8, 1, 8, 0, 8, 1, 8, 0, 8],
				[1, 0, 1, 8, 1, 0, 1, 0, 1, 8, 1, 0, 0, 0, 0, 0, 1],
				[8, 0, 8, 1, 8, 0, 8, 0, 8, 1, 8, 0, 8, 1, 8, 1, 8],
				[1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 8, 1, 0, 1],
				[8, 1, 8, 1, 8, 0, 8, 0, 8, 1, 8, 0, 8, 1, 8, 0, 8],
				[1, 0, 1, 8, 1, 0, 1, 0, 1, 8, 1, 0, 0, 0, 0, 0, 1],
				[8, 0, 8, 1, 8, 0, 8, 1, 8, 1, 8, 0, 8, 1, 8, 0, 8],
				[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 8, 1, 0, 1],
				[8, 0, 8, 1, 8, 0, 8, 1, 8, 0, 8, 0, 8, 1, 8, 1, 8],
				[1, 0, 1, 8, 1, 0, 1, 8, 1, 0, 0, 0, 0, 0, 0, 0, 1],
				[8, 1, 8, 1, 8, 0, 8, 1, 8, 1, 8, 0, 8, 1, 8, 0, 8],
				[1, 0, 0, 0, 0, 0, 0, 0, 1, 8, 1, 0, 1, 8, 1, 0, 1],				
				[8, 0, 8, 1, 8, 0, 8, 0, 8, 1, 8, 1, 8, 1, 8, 0, 8],
				[1, 0, 1, 8, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
				[8, 1, 8, 8, 8, 1, 8, 1, 8, 1, 8, 1, 8, 1, 8, 1, 8]
				]
else:
  mapGlobal = [[
    [8,1,8,1,8,1,8,1,8,1,8,1,8,8,8,1,8],
    [1,0,0,0,0,0,0,0,0,0,0,0,1,8,1,0,1],
    [8,0,8,1,8,0,8,0,8,1,8,0,8,1,8,0,8],
    [1,0,1,8,1,0,1,0,1,8,1,0,0,0,0,0,1],
    [8,0,8,1,8,0,8,0,8,1,8,0,8,1,8,1,8],
    [1,0,0,0,0,0,1,0,0,0,0,0,1,8,1,0,1],
    [8,0,8,1,8,0,8,0,8,1,8,0,8,1,8,0,8],
    [1,0,1,8,1,0,1,0,1,8,1,0,0,0,0,0,1],
    [8,1,8,8,8,1,8,1,8,8,8,1,8,1,8,1,8]
    ]]
allGlobalMaps=[]
flagLocalization=0
startPositionX=0
finishPositionX=0
startPositionY=0
finishPositionY=0
NowX=1
NowY=1
X=1
Y=1
directionMap=0
# Реальный робот
if(realRobot==1):
  s=40
  a=90
# Для 2D
else:
  s=52.5
  a=90
# Функции

# Отладочная функция
def otladka(massiv,argyment):
  if(massiv==0 and argyment!="null"):
    print(argyment)
    print("____________________________________________")
  elif(massiv==1 and argyment!="null"):
    for i in range(len(argyment)):
      print(argyment[i])
    print("____________________________________________")
  else:
    return
# Функция поворота карты
def rotateMap(map):
  # Создаем массив для уже повернутой карты
  newMap=[]
  # Выбор столбца
  for j in range(len(map[0])):
    # Добавление строки
    newMap.append([])
    # Выбор строки
    for i in range(len(map)):
      # Добавление элемента из старой карты в 0-ую позицию в новую карту
      newMap[j].insert(0, map[i][j])
  # Возращение повернутой карты
  return newMap
# Функция отрисовки карты
# Функция пробежки по локальной карте
def comparator(x,y,map):
  global mapLocal
  for i in range(len(mapLocal)):
    for j in range(len(mapLocal[1])):
      if(mapLocal[i][j]!=8 and map[y+i][x+j]!=mapLocal[i][j]):
        return 0
  return 1
def drawMap(xn,yn):
  stringsX=2*xn+1
  stringsY=2*yn+1
  # Если мы не превысили кол-ва секторов на полигоне, то...
  if(len(mapLocal)<=stringsX and stringsY>=len(mapLocal[0])):
    # Мы при помощи for-а построчно выводим локальную карту
      GraphicMap(30)
  # Иначе...
  else:
    # Мы очищаем экран и выводим "То-ва-ри-ик-щи, я, бух-ик-ой, ик..."
    # Для реального робота
    if(realRobot==1):
      clear()
      drawingText("То-ва-ри-ик-щи, я, бух-ик-ой, ик...", 40, 40, 20)
      redraw()
    # Для 2D
    else:
      clear()
      print("То-ва-ри-ик-щи, я, бух-ик-ой, ик...")
      # Не забываем разделитель (и привести в чуство товарища Якута (: )
      print("-------------------------------------------------------------------------------")
# Функция графической отрисовки карты
def GraphicMap(step):
  # Очистка экрана для новой карты
  clear()
  # Пробежка по массиву
  brick.display().setPainterWidth(1)
  for y in range(1,len(mapLocal),2):
    for x in range(1,len(mapLocal[0]),2):
      # Если сектор - не куб, то...
      if(mapLocal[y][x]==0):
        # Мы установливаем красный цвет кисти...
        PainterColor("darkRed")
        # И рисуем прямоугольничек
        drawingRect(x//2*step,y//2*step,step,step,True)
      # Иначе...
      else:
        # Мы установливаем черный цвет кисти...
        PainterColor("black")
        # И рисуем прямоугольничек
        drawingRect(x//2*step,y//2*step,step,step,True)
  # Перезадача цвета кисти для линии
  brick.display().setPainterWidth(3)
  PainterColor("white")
  # Пробежка по массиву для горизонтальной линии
  for y in range(0,len(mapLocal),2):
    for x in range(1,len(mapLocal[0]),2):
      #  Если у нас есть стена, то...
      if(mapLocal[y][x]==1):
        # Пересчет координат
        x0=x//2*step
        xj=x//2*step+step
        yi=y//2*step
        # Отрисовка стенки
        drawingLine(x0,yi,xj,yi)
  # Пробежка по массиву для вертикальной линии
  for y in range(1,len(mapLocal),2):
    for x in range(0,len(mapLocal[0]),2):
      # Если у нас есть стена, то...
      if(mapLocal[y][x]==1):
        # Пересчет координат
        xj=x//2*step
        yi=x//2*step+step
        y0=y//2*step
        # Отрисовка стенки
        drawingLine(xj,y0,xj,yi)
  for i in range(len(mapLocal)):
    print(mapLocal[i])
  print("-----------------------------------")
# Функция вывода в консоль абсолютного угла
def printDirection():
  global direction
  print(direction)

# Функция пересчета абсолютного угла
def getY():
  # Введение глобальных переменных
  global direction, yawOld, n
  # Чтение угла гироскопа
  yaw=Gyroscope()[6]/1000
  # Вычисление дельтаY и Y(старое)
  deltaY=yaw-yawOld
  yawOld=yaw
  # Вычисление n
  n+=-round(deltaY/320)
  # Вычисление абсолютного угла
  direction=round(yaw+n*360+bias)
  
# Функция движения по гироскопу
def runGyroscope(s,v,k,kWall,distante,distanteU,distanteStop):
  # Объявление глобальных и локальных переменных
  global direction, angle, realRobot
  colourSensor=[]
  pi = math.pi
  # Для реального робота
  if(realRobot==1):
    d = 8.5
    cpr = 574
  # Для 2D
  else:
    d = 5.6
    cpr = 360
  uWall=0
  flag=0
  n=1
  a=0
  widthline=2 * cpr / (pi * d)
  # Запись угла, на который будем выравниваться, в переменную
  directionAlignment=angle
  # Пересечет расстояние из см в энкодеры
  encoders = s * cpr / (pi * d)
  # Обнуление энкодеров
  ResetR()
  ResetL()
  # Цикл движения (едем, пока либо энкодеры не превысят необходимое значение,либо пока стена не станет слишком близко)
  while(abs(EncoderL())<encoders and sensorD1()>distanteStop):
    # Персчет ошибки и упраляющего воздействия
    errGyroscope=directionAlignment-direction
    uGyroscope=k*errGyroscope
    # Если у обоих дачиков расстояние до стены меньше заданного, то...
    if(sensorA1()<distanteU and sensorA2()<distanteU):
      # Мы стараемся ехать посередине
      errWall=sensorA1()-sensorA2()
      uWall=errWall*kWall
    # Если расстояние до стены больше заданого у левого и у правого расстояние до стены меньше заданного, то...
    elif(sensorA1()<distanteU and sensorA2()>=distanteU):
      # Мы пересчитываем упраляющее воздействие по стене по одному датчику
      errWall=sensorA1()-distante
      uWall=errWall*kWall
    # Если расстояние у обоих больше заданного, то управляющее воздействие по стене - 0
    else:
      uWall=0
    #print(uWall)
    # Пересчет общего управляющего воздействия
    u=uGyroscope+uWall
    # Подача пощности на моторы
    MotorL(v-u)
    MotorR(v+u)
    # Проверка флага
    if(sensorA6()>50 and flag==0):
      flag=1
      encoders = s * cpr / (pi * d)
      enStart=EncoderR()
    # Запись показаний датчика в массив
    if(flag==1 and n<5):  
      colourSensor.append(sensorA6())
    # Считывание штрих-кода
    if(flag==1 and EncoderR()>enStart+n*widthline and n<5):
      n+=1
      a=a*2+int(sensorA6()>40)
    # Чтобы робот не дергался, ждем 10 мс
    Wait(5)
  
  # Сброс переменных в конце
  if(flag==1 and n>=5):
    #print(a,",",colourSensor)
    flag=0
    n=1
    a=0
    
    
# Функция поворота
def rotateGyroscope(a,k,eps):
  # Объявление глобальных переменных
  global direction
  # Запись необходимого угла в переменную угла в переменную
  directionRotate=direction+a
  # Цикл поворота
  while(abs(directionRotate-direction)>eps):
    # Высчет ошибки и управляющего воздействия
    err=directionRotate-direction
    u=k*err
    if abs(u)<15:
      if u > 0:
        u = 15
      else:
        u = -15  
    # Подача мощности на моторы
    MotorL(-u)
    MotorR(u)
    # Чтобы робот не глючил, ждем 10 мс
    Wait(2.5)
  MotorLStop()
  MotorRStop()
  Wait(500)
  

# Функция корректировки
def corret(v):
  # Объявление глобальных переменных
  global bias, angle,direction
  # Отъезд назад
  ResetL()
  MotorL(-v)
  MotorR(-v)
  Wait(2000)
  # Моторы — стоп
  MotorLStop()
  MotorRStop()
  #print(direction,bias,sep=", ")
  # Пересчет ошибки
  bias=bias+(angle-direction)
  Wait(1000)
  #print(direction,bias,sep=", ")
  # Возвращание на исходную
  MotorL(v)
  MotorR(v)
  # Запоминаем энкодеры для реального робота
  if(realRobot==1):
    En_Old=EncoderL()*0.5
  # Запоминаем энкодеры для 2D
  else:
    En_Old=EncoderL()
  while(EncoderL()<En_Old):
    Wait(10)
  # Моторы - стоп
  MotorLStop()
  MotorRStop()

# Функция ППР
def RHR(distante, a, s):
  # Объявление глобальных переменных
  global angle
  # Тело цикла
  while(flagLocalization==0 and battery()>10.9):
    # Если справа свободно - то поворот, изменение абсолютного угла, пересчет направления, перерисовка карты и проезд
    if(sensorA1()>distante):
      #print(sensorA1())
      brick.say("Поверните направо, во двор, товарищ!")
      rotateGyroscope(a,1,1)
      angle=angle+a
      newDirection(1)
      runGyroscope(s,50,1.5,2,20,25,10)
      redrawMapLocal()
      Localization()
    # Если спереди свободно и справа стена - то проезд и перерисовка карты 
    elif(sensorD1()>distante):
      runGyroscope(s,50,1.5,2,20,25,10)
      redrawMapLocal()
      Localization()
    # Если везде стена - то поворот, корректировка, пересчет направления и изменение абсолютного угла
    else:
      brick.say("Поверните налево, во двор, товарищ!")
      rotateGyroscope(-a,1,1)
      angle=angle-a
      newDirection(-1)
      if(realRobot==1):
        corret(50)
  MotorLStop()
  MotorRStop()
  
# Функция локализации на одномерной карте
def Localization():
  # Объявление глобальных переменных
  global allGlobalMaps, mapLocal, flagLocalization, startPositionX, finishPositionX, finishPositionY, startPositionY, NowX, NowY, Y, X
  # Количество совпадений изначально равно 0
  coincidence=0
  for i in range(4):
    # Пробегание for-ом по столбцам глобальной карты
    for y in range(len(allGlobalMaps[i])-len(mapLocal)+1):
      # Пробегание for-ом по строкам глобальной карты
      for x in range(len(allGlobalMaps[i][1])-len(mapLocal[1])+1):
        # Если флаг локализции - true, то мы добавляем к количеству совпадений +1 и запломинаем нынешние стартовую и нынешнюю позицию
        if(comparator(x,y,allGlobalMaps[i])==1):
          coincidence+=1
          if(i==0):
            finishPositionX=NowX+x
            finishPositionY=NowY+y
            startPositionX=X+x
            startPositionY=Y+y
          if(i==1):
            finishPositionX=NowY+x
            finishPositionY=NowX+y
            startPositionX=Y+x
            startPositionY=X+y
          if(i==2):
            finishPositionX=NowX-x
            finishPositionY=NowY-y
            startPositionX=X-x
            startPositionY=Y-y
          if(i==3):
            finishPositionX=NowX-y
            finishPositionY=NowY-x
            startPositionX=X-y
            startPositionY=Y-x
        # Если количество совпадений больше чем 1, то мы счтиаем, что не локализовались, и выходим из функции локализации
        if(coincidence>1):
          return
  # Если совпадений вовсе нету, то мы считаем, что у нас либо неправильно построена локальная карта или неправельно выдана глобальная карта, выводим сообщение об ошибке и выходим из программы
  if(coincidence==0):
    # Вывод на экран и его перерисовка
    addLabel("Error!",100,100)
    redraw()
    # Моторы - стоп
    MotorLStop()
    MotorRStop()
    # Ждем немного. чтобы пользователь увидел сообщение об ошибке
    Wait(10000)
    # Выход  из программы
    flagLocalization=1
    return
  # Если мы дошли сюда(т.е. количество совпадений равно 1), то мы поднимаем флаг локализации и выводим на экран стратовую и текущую позицию
  flagLocalization=1
  # Вывод на экран стартовой и текущей позиции и перерисовка экрана
  brick.display().clear()
  addLabel(startPositionX,100,100)
  addLabel("start - x:",10,100)
  addLabel(startPositionY,200,100)
  addLabel("y:",150,100)
  addLabel(finishPositionX,100,200)
  addLabel("finish - x:",10,200)
  addLabel(finishPositionY,200,200)
  addLabel("y:",150,200)
  redraw()
# Функция считывания данных
def readMapLocal(Distante):
  # Считываем данные с датчиков, переводим их в нули и еденицы и записываем в массив Data
  data=[int(sensorA2()<Distante),int(sensorD1()<Distante),int(sensorA1()<Distante)]
  # Возвращаем Data
  return data
# Функция записи в локальную карту
def writeMapLocal(data):
  # Вводим глобальные переменные - нынешную позицию по х и у и локальную карту
  global NowX, NowY, mapLocal
  # Записываем массив координат
  buf=[[NowY,NowX-1],[NowY-1,NowX],[NowY,NowX+1],[NowY+1,NowX]]
  # Цикл с повторениями 4 раза
  for i in range(4):
    # Проверяем, что наша Data не -1, т.е. у нас что-то есть
    if(data[i]!=-1):
      # Если да, то мы это записываем в локальную карту
      mapLocal[buf[i][0]][buf[i][1]]=data[i]
  # Калибровка и запуск таймера
# Функция пересчета направления
def newDirection (turn):
  # Ввод глобальных переменных
  global direction, directionMap
  # Если у нас направление у нас меньше 0 (т.е. мы поворачиваемся на с С на З), то...
  if(directionMap+turn<0):
    # То мы приравниваем направление 3-м (значение З)
    directionMap=3
  # Иначе...
  else:
    # Мы занавого пересчитываем напраление
    directionMap=(directionMap+turn)%4
# Функция персчета координат
def newCoordinates():
  # Объявление глобальных переменных
  global directionMap, NowX, NowY
  # Если мы направлены на С, то...
  if(directionMap==0):
    # То у уменьшается на 2
    NowY-=2
  # Если мы направлены на В, то...
  elif(directionMap==1):
    # То х увеличивается на 2
    NowX+=2
  # Если мы направлены на Ю, то...
  elif(directionMap==2):
    # То у увеличивается на 2
    NowY+=2
  # Если мы направлены на З, то...
  else:
    # То х уменьшается на 2
    NowX-=2
# Функция расширения локальной карты
def ExtensionMapLocal():
  # Объявление глобальныух переменных
  global mapLocal, NowX, NowY, directionMap, X, Y
  # Если мы направлены на С, то...
  if(directionMap==0):
    # Мы добавляем 2 строчки сверху...
    mapLocal.insert(0,[])
    mapLocal.insert(0,[])
    # И заполняем при помощи цикла их восьмерками
    for i in range(len(mapLocal[2])):
      mapLocal[0].append(8)
      mapLocal[1].append(8)
    # Корректируем кординату у
    NowY+=2
    Y+=2
  # Если мы направлены на В, то...
  elif(directionMap==1):
    # Мы в внутренних массивах в конце добавляем по 2 восьмерки, т.е. добавляем 2 столбца
    for i in range(len(mapLocal)):
      mapLocal[i].append(8)
      mapLocal[i].append(8)
  # Если мы направлены на Ю, то...
  elif(directionMap==2):
    # Мы добаляем 2 строчки снизу
    mapLocal.append([])
    mapLocal.append([])
    # И при помощи цикла заполняем их восьмерками
    for i in range(len(mapLocal[0])):
      mapLocal[-1].append(8)
      mapLocal[-2].append(8)
  # Если мы направлены на З, то...
  else:
    # Мы в внутренних массивах в начале вставляем по 2 восьмерки, т.е. добавляем 2 столбца
    for i in range(len(mapLocal)):
      mapLocal[i].insert(0,8)
      mapLocal[i].insert(0,8)
    # Корректируем кординату х
    NowX+=2
    X+=2
  # insert() - функция вставки элемента в массив. имя массива.insert(каким номером у нас будет стоять элемент, сам элемент)
# Функция перерисовки длокальной карты
def redrawMapLocal():
  # Объявление глобальных переменных
  global directionMap, NowX, NowY, mapLocal, Y, X
  # Пересчет координат
  newCoordinates()
  # Если хоть одна координата выходит за пределы локальной карты, то...
  if(NowY<0 or NowY>len(mapLocal)-1 or NowX>len(mapLocal[0])-1 or NowX<0):
    # Мы расширяем локальную карту
    ExtensionMapLocal()
  # В нынешную позицию мы записываем 0
  mapLocal[NowY][NowX]=0
  # Считываем показания датчиков
  sensor_data=readMapLocal(40)
  # Если направление у нас С, то...
  if(directionMap==0):
    # Мы записываем так - З = лево, С = перед, В = право, Ю = -1
    writeMapLocal([sensor_data[0],sensor_data[1],sensor_data[2],-1])
  # Если направление у нас В, то...
  elif(directionMap==1):
    # Мы записываем так - C = лево, В = перед, Ю = право, З = -1
    writeMapLocal([-1,sensor_data[0],sensor_data[1],sensor_data[2]])
  # Если направление у нас Ю, то...
  elif(directionMap==2):
    # Мы записываем так - З = лево, Ю = перед, В = право, С = -1
    writeMapLocal([sensor_data[2],-1,sensor_data[0],sensor_data[1]])
  # Если направление у нас З, то...
  else:
    # Мы записываем так - Ю = лево, З = перед, С = право, В = -1
    writeMapLocal([sensor_data[1],sensor_data[2],-1,sensor_data[0]])
  # Остановка моторов для отрисовки
  MotorLStop()
  MotorRStop()
  # Отрисовка карты
  if(realRobot==0):
    # Для реального робота
    drawMap(8,8)
  else:
    # Для 2D
    drawMap(8,4)
# Предстартовая подготовка

# Калибровка гироскопа
if(realRobot==1):  
  # Для реального  робота
  CalibrateSet((-234, 16, -5, -122, 90, 4130))
else:
  # Для 2D
  Calibrate(200)
  Wait(100)
# Запуск постоянного пересчета угла гироскопа
tim=Timer(100)
tim.timeout.connect(getY)
printTimer=Timer(300)
#printTimer.timeout.connect(printDirect
# Выбор режима: обычный или оталдочный
flagOtladka=0
otladkaFlag=0
while(flagOtladka==0):
  if(brick.keys().isPressed(1)):
    flagOtladka=1
    otladkaFlag=1
  elif(brick.keys().isPressed(108)):
    flagOtladka=1
    otladkaFlag=0

# Основная программа

# Сброс энкодеров  вначале программы
ResetL()
ResetR()
allGlobalMaps.append(mapGlobal)
for i in range(3):
  allGlobalMaps.append(rotateMap(allGlobalMaps[i]))
if(otladkaFlag==0):
  # Считывае показаний с датчиков
  data=readMapLocal(40)
  # Запись в локальную карту
  writeMapLocal([data[0],data[1],data[2],-1])
  # Поворот для измерения сзади
  rotateGyroscope(90,1,1)
  # Считывае показаний с датчиков
  data=readMapLocal(40)
  # Запись в локальную карту
  writeMapLocal([-1,data[0],data[1],data[2]])
  # Поворот обратно
  rotateGyroscope(-90,1,1)
  # Вывести локальную карту
  if(realRobot==0):
    # Для реального робота
    drawMap(8,8)
  else:
    # Для 2D
    drawMap(8,4)
  # ППР
  RHR(s,a,s)
  # Задержка для просмотра результата
  Wait(10000)
else:
  for i in range(len(allGlobalMaps)):
    otladka(1,allGlobalMaps[i])
# Завершение работы
