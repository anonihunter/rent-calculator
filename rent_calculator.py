from calc import rent_calculation

print('-- Rent Calcualtion - Mini Projects --')
print('--------------------------------------')

rent = int(input('Enter Room Rent(₹): '))
elec_Bill = int(input('Enter Electricity Bill(₹): '))
food_Spend = int(input('Enter Food Spend(₹): '))
miscell = int(input('Enter Extra/Miscellenous Spends(₹): '))
no_of_persons = int(input('Enter No of Persons(₹): '))

print('--------------------------------------')
print(f'Per Head: (₹){rent_calculation(rent, elec_Bill, food_Spend, miscell, no_of_persons)}')