// C++ code
//

#define LED 13
#define PERIOD 15

char* text1 = "hola";
int string_length;

void setup()
{
  pinMode(LED_BUILTIN, OUTPUT);
  string_length = strlen(text1);
}

void loop()
{
  for(int i=0 ; i< string_length; i++){
  	send_byte(text1[i]);
  }
  delay(1000);
}

void send_byte(char my_byte){
	digitalWrite(LED , LOW);
  	delay(PERIOD);
  
  for(int i=0;i<8;i++){
  	digitalWrite(LED, (my_byte&(0x01<<i)) !=0);
    delay(PERIOD);
  }
	
  digitalWrite(LED, HIGH);
  delay(PERIOD);
}