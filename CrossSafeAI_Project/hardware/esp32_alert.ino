// CrossSafe AI - ESP32 warning output prototype (bench test only)
const int GREEN_LED=18, YELLOW_LED=19, RED_LED=21, BUZZER=23;
String input="";
void setup(){ Serial.begin(115200); pinMode(GREEN_LED,OUTPUT); pinMode(YELLOW_LED,OUTPUT); pinMode(RED_LED,OUTPUT); pinMode(BUZZER,OUTPUT); }
void allOff(){ digitalWrite(GREEN_LED,LOW); digitalWrite(YELLOW_LED,LOW); digitalWrite(RED_LED,LOW); noTone(BUZZER); }
void loop(){
  while(Serial.available()){ char c=Serial.read(); if(c=='\n'){
    input.trim(); allOff();
    if(input=="CLEAR") digitalWrite(GREEN_LED,HIGH);
    else if(input=="CAUTION"){digitalWrite(YELLOW_LED,HIGH); tone(BUZZER,900,180);}
    else if(input=="DANGER"){digitalWrite(RED_LED,HIGH); tone(BUZZER,1600);}
    else {digitalWrite(YELLOW_LED,HIGH); tone(BUZZER,500,400);}
    input="";
  } else input+=c; }
}
