func dailyRateFrom(hourlyRate: Int) -> Double {
  let billableHoursInDay = 8
  return Double(hourlyRate * billableHoursInDay)
}

func monthlyRateFrom(hourlyRate: Int, withDiscount discount: Double) -> Double {
  // Hourly rate * 8 * 22 * discount, right?
  return dailyRateFrom(hourlyRate: hourlyRate) * 22 * (1 - (discount / 100))
}

func workdaysIn(budget: Double, hourlyRate: Int, withDiscount discount: Double) -> Double {
  let adjustedHourlyRate: Double = Double(hourlyRate) * (1 - (discount / 100))
  let totalHours: Double = budget / adjustedHourlyRate
  let totalDays: Double = totalHours / 8
  return totalDays.rounded(.down)
}
