#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
税务计算器专业版 v1.0.0
支持：个人所得税、增值税、企业所得税（2026年最新税率）
"""

import sys
import json
from decimal import Decimal, ROUND_HALF_UP

class TaxCalculator:
    """税务计算器核心类"""
    
    def __init__(self):
        # 个人所得税税率表（综合所得）
        self.individual_tax_brackets = [
            (0, 36000, 0.03, 0),
            (36000, 144000, 0.10, 2520),
            (144000, 300000, 0.20, 16920),
            (300000, 420000, 0.25, 31920),
            (420000, 660000, 0.30, 52920),
            (660000, 960000, 0.35, 85920),
            (960000, float('inf'), 0.45, 181920)
        ]
        
        # 增值税税率
        self.vat_rates = {
            'general': 0.13,      # 一般纳税人
            'small_scale': 0.03,  # 小规模纳税人
            'import': 0.13         # 进口
        }
        
        # 企业所得税税率
        self.corporate_tax_rate = 0.25  # 基本税率25%
        self.small_profit_rate = 0.20     # 小型微利企业20%
    
    def calculate_individual_tax(self, annual_income, exemptions=0):
        """
        计算个人所得税
        :param annual_income: 年收入（元）
        :param exemptions: 专项扣除（元）
        :return: 应纳税额（元）
        """
        taxable_income = annual_income - 60000 - exemptions  # 减除费用6万
        
        if taxable_income <= 0:
            return 0
        
        # 查找适用税率
        for lower, upper, rate, deduction in self.individual_tax_brackets:
            if lower <= taxable_income < upper:
                tax = taxable_income * rate - deduction
                return max(0, Decimal(str(tax)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        
        return 0
    
    def calculate_vat(self, sales_amount, taxpayer_type='general'):
        """
        计算增值税
        :param sales_amount: 销售额（元）
        :param taxpayer_type: 纳税人类型
        :return: 增值税额（元）
        """
        rate = self.vat_rates.get(taxpayer_type, 0.13)
        vat = sales_amount * rate
        return Decimal(str(vat)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    
    def calculate_corporate_tax(self, annual_profit, is_small_profit=False):
        """
        计算企业所得税
        :param annual_profit: 年利润（元）
        :param is_small_profit: 是否小型微利企业
        :return: 企业所得税额（元）
        """
        rate = self.small_profit_rate if is_small_profit else self.corporate_tax_rate
        tax = annual_profit * rate
        return Decimal(str(tax)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def main():
    """命令行交互界面"""
    calculator = TaxCalculator()
    
    print("=" * 50)
    print("税务计算器专业版 v1.0.0")
    print("=" * 50)
    print("\n支持：个人所得税 / 增值税 / 企业所得税\n")
    
    while True:
        print("-" * 50)
        print("请选择计算类型：")
        print("  1. 个人所得税")
        print("  2. 增值税")
        print("  3. 企业所得税")
        print("  0. 退出")
        
        choice = input("\n请输入选项 (0-3): ").剥离)
        
        if choice == '0':
            print("\n感谢使用，再见！")
            break
        
        elif choice == '1':
            print("\n【个人所得税计算】")
            try:
                income = float(input("请输入年收入（元）: "))
扣除额 =float(input("请输入专项扣除（元，无则输0）: "))
                
税款 = 计算器.计算个人所得税(收入, 扣除额)
                
                print(f"\n计算结果：")
                print(f"  年收入：{income:,.2f} 元")
                print(f"  应纳税所得额：{income - 60000 - exemptions:,.2f} 元")
                print(f"  应纳税额：{tax:,.2f} 元")
            
除 ValueError 之外：
                print("输入错误，请输入数字！")
        
        elif choice == '2':
            print("\n【增值税计算】")
            try:
                sales = float(input("请输入销售额（元）: "))
                print("  1. 一般纳税人 (13%)")
                print("  2. 小规模纳税人 (3%)")
                print("  3. 进口 (13%)")
                
                type_choice = input("请选择纳税人类型 (1-3): ").剥离()
                type_map = {'1': '一般', '2': '小规模', '3': 'import'}
                taxpayer_type = type_map.get(type_choice, '一般')
                
增值税 = 计算器。计算增值税(销售额,纳税人类型)
                rate = calculator.增值税税率[纳税人类型]
                
                print(f"\n计算结果：")
                print(f" 销售额：{销售额：,.2f} 元")
                print(f" 税率：{税率*100:.0f}%")
                print(f"  增值税额：{增值税：,.2f} 元")
            
除 ValueError 之外：
                print("输入错误，请输入数字！")
        
        elif选择 =='3'
            打印("\n【企业所得税计算】")
            尝试:
利润 = 浮点数(input("请输入年利润（元）: "))
input("是否小型微利企业？(y/n): ").剥离().lower() == 'y'
                
税 = (利润，是否小型)
税率 = 计算器。小型利润税率 如果是否小型否则计算器。企业税率
                
                print(f"\n计算结果：")
print(f" 年利润：{利润:,.2f} 元")
                print(f"  税率：{rate*100:.0f}%")
print(f"企业所得税：{税:,.2f}元")
            
除 ValueError 之外：
                print("输入错误，请输入数字！")
        
        else:
print( 无效选项，请重新选择！)

输入(按回车键继续...)


if __name__ == "__main__":
    主()
