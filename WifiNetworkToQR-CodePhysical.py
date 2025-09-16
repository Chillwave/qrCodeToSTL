import segno
from pic2stl import image_to_stl
wifiSSID = "attwifi"
wifiPass = "noPass"
qrcontents = "WIFI:S:"+wifiSSID+";T:WPA;P:"+wifiPass+";;"
qrcode = segno.make(qrcontents)

qrcode.save(wifiSSID+'_WiFi-QR.png')
# save to PNG
image_to_stl(wifiSSID+'_WiFi-QR.png', wifiSSID+'_WiFi-QR.stl', extrusion_height=2, add_base=False, base_thickness=1)
# Save to bordered STL
