from math import floor

# 🔶 Program menu
def start_app():
	print()
	print(' /\\_/\\  ', '( o.o )', ' > ^ < ', sep='\n')
	print()
		
		
# 🔶 Calculation of the commission for a single receipt
def get_comm_for_receipt(receipt):
	if receipt < 80:
		return 0
	elif receipt < 100:
		return 1
	elif receipt < 140:
		return 2
	elif receipt < 220:
		return 3
	elif receipt < 240:
		return 4
	elif receipt < 320:
		return 5
	elif receipt < 340:
		return 6
	elif receipt < 380:
		return 7
	elif receipt < 460:
		return 8
	elif receipt < 600:
		return 9
	else:
		return 15  # in case an individual receipt is >= 600
		
		
# 🔶 Commission for foreigners: 3% of the amount, rounded
def calc_foreign_comm(total):
	foreign_comm = total * 0.03
	return floor(foreign_comm + 0.5)
	
	
start_app()

receipts = [int(x) for x in input("🔅 Enter the receipt amounts, separated by spaces: ").split()]
total_sum = sum(receipts)
total_comm = 0

if total_sum < 600:  # calculate the commission separately for each receipt
	
	print()
	for i in range(len(receipts)):
		comm = get_comm_for_receipt(receipts[i])
		total_comm += comm
		print(f"🔹 Receipt {i + 1}: {receipts[i]} → commission ${comm}")
		
else:  # apply the general rule: >= 600
	total_comm = 15
	extra = total_sum - 600
	
	if extra > 0:
		add_blocks = extra // 140  # number of blocks of 140 each
		total_comm += add_blocks * 3

print()
print(f"💲 Total amount: ${total_sum}")
if total_sum >= 600:
	print(f"💲 Total commission: $15 + $3 x {add_blocks} → ${total_comm}")
else:
	print(f"💲 Total commission: ${total_comm}")
	
print()
foreign = input("🔅 Is there a commission for foreigners? y/n ")
if foreign == "y":
	print()
	receipts_f = [int(x) for x in input("🔅 Enter the receipt amounts, separated by spaces: ").split()]
	total_sum_f = sum(receipts_f)
	total_comm_f = calc_foreign_comm(total_sum_f)
	print()
	print(f"💲 Total amount: ${total_sum_f}")
	print(f"💲 Commission (3% of the amount): ${total_comm_f}")

if total_comm > 0 and foreign == "y":
    print()
    print(f"💲 Total: ${total_comm + total_comm_f}")

print()
print(" 💰" * 3)