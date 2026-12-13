# Breguet Menzil ve Havada Kalış Hesabı (Python)

Bir jet uçağının menzilini ve havada kalış süresini, ISA atmosferini kullanarak
irtifa ve Mach sayısına göre hesaplayan Python programı.

## Yöntem
- Atmosfer: ISA (0-20 km), önceki projedeki `isa-hesaplayici` ile aynı formüller
- Sürükleme: parabolik kutup eğrisi, `CD = CD0 + K CL^2`, `K = 1 / (pi AR e)`
- Sabit irtifa ve Mach'ta uçak yakıt yaktıkça hafifler, bu yüzden `CL` ve `L/D` değişir.
  Bunu hesaba katmak için Breguet denklemi yakıt ağırlığı üzerinden sayısal integre edilir:

      dR = (V / c) (L/D) dW / W
      dE = (1 / c) (L/D) dW / W

  (`c`: birim itki başına yakıt tüketimi, `V = M a`)

## Doğrulama
`L/D` ortalama değerle sabit alındığında kapalı form Breguet
`R = (V/c)(L/D) ln(W0/W1)` ile karşılaştırıldı: 11 km, Mach 0,75 için
sayısal 6230 km, kapalı form 6272 km (fark yaklaşık %0,7).

## Çalıştırma
    pip install numpy matplotlib
    python breguet.py

`menzil_mach.png` ve `menzil_irtifa.png` grafiklerini üretir.

## Örnek uçak (varsayımsal)
Kalkış kütlesi 15000 kg, yakıt 4000 kg, kanat alanı 30 m², CD0 = 0,020,
AR = 8, e = 0,8, TSFC = 0,6 1/saat. Değerler gerçek bir uçağa ait değildir;
kendi uçağına göre dosyanın başındaki sabitlerden değiştirebilirsin.

## Sınırlar
- Sıkıştırılabilirlik (dalga) sürüklemesi modellenmedi; yüksek Mach'ta menzil olduğundan iyimser çıkar.
- TSFC sabit alındı (gerçekte irtifa ve hıza bağlıdır).
- İniş, tırmanış ve yakıt rezervi hesaba katılmadı.
