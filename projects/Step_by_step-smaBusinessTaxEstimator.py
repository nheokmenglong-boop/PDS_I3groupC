def calculate_vat(revenue, expenses_with_vat):
  output_vat = revenue * 0.10
  input_vat = expenses_with_vat * 0.10
  net_vat = output_vat - input_vat
  return output_vat, input_vat, max(0, net_vat)


def calculate_salary_tax(salary_khr):
  # Simplified progressive brackets (in KHR)
  if salary_khr <= 1500000:
    return 0
  elif salary_khr <= 2000000:
    return (salary_khr - 1500000) * 0.05
  else:
    return (500000 * 0.05) + ((salary_khr - 2000000) * 0.10)


def run_tax_wizard():
  print('--- Step-by-Step Monthly Tax Estimator ---')
  rev = float(input('Step 1: Enter monthly taxable sales ($): '))
  exp = float(input('Step 2: Enter taxable business purchases ($): '))
  sal = float(input('Step 3: Enter employee monthly salary (KHR): '))

  out_v, in_v, payable_vat = calculate_vat(rev, exp)
  salary_tax = calculate_salary_tax(sal)

  print('\n--- Tax Breakdown ---')
  print(f'Output VAT (10%): ${out_v:.2f} | Input VAT Credit: ${in_v:.2f}')
  print(f'-> Net VAT Payable: ${payable_vat:.2f}')
  print(f'-> Employee Salary Tax Payable: {salary_tax:,.0f} KHR')


if __name__ == '__main__':
  run_tax_wizard()
