import time

def run_health_analysis(task):
    """
    Эта функция берет задачу, анализирует цифры и обновляет результат.
    """
    time.sleep(2)
    
    recommendations = []
    
    # 1.Анализируем давление
    if task.blood_pressure > 130:
        recommendations.append("Давление повышено. Рекомендуется снизить количество соли в рационе и проверить кардио-нагрузки.")
    elif task.blood_pressure < 90:
        recommendations.append("Давление понижено. Рекомендуется консультация терапевта, пейте больше воды.")
    else:
        recommendations.append("Давление в пределах нормы.")

    # 2.Анализируем сахар
    if task.blood_sugar > 6.0:
        recommendations.append("Уровень сахара выше нормы! Ограничьте быстрые углеводы и сдайте анализ на гликированный гемоглобин.")
    elif task.blood_sugar < 3.3:
        recommendations.append("Уровень сахара ниже нормы (гипогликемия).")
    else:
        recommendations.append("Сахар в крови в норме.")

    final_result = "\n".join(recommendations)

    task.result = final_result
    task.status = 'completed'
    task.save()