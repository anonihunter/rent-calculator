def rent_calculation(room_rent, electricity_bill, food, miscellenous, Persons):
    total_Bill = room_rent + electricity_bill + food + miscellenous
    total_Persons = Persons

    each_contribution = total_Bill // total_Persons

    return each_contribution
