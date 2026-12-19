char_1_name="sagar"
char_1_health=100

char_2_name="suhani"
char_2_health=50

def take_damage(health,amount):
  new_health=health-amount
  return new_health


char_1_health=take_damage(char_1_health,30)
char_2_health=take_damage(char_2_health,20)

print(f"{char_1_name}has {char_1_health} point are left")
print(f"{char_2_name}has {char_2_health} point are left")



 
