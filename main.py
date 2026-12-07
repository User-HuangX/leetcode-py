from bisect import bisect_left
import collections
import heapq
from math import inf
from typing import Counter, Optional
from collections import deque, OrderedDict


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class LRUCache:
    def __init__(self, capacity: int):
        self.cache: OrderedDict[int, int] = collections.OrderedDict()
        self.capacity: int = capacity

    def get(self, key: int) -> int:
        item = self.cache.get(key)
        if item is None:
            return -1
        self.cache.move_to_end(key)
        return item

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 使用嵌套字典的方式进行，其中cur = curxxx都是指针迭代的方式
class Trie:
    # 初始化一个空节点让别的数组能指向他
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            cur = cur.setdefault(ch, {})
        cur["#"] = True

    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            if ch not in cur:
                return False
            cur = cur[ch]

        return cur.get("#", False)

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            if ch not in cur:
                return False
            cur = cur[ch]
        return True


# 技巧就是维护一个正常的维护一个最小的，最小的不比他小时加入当前最小的，队列也同样使用吧，因为这是有序结构
class MinStack:
    def __init__(self):
        self.st = []
        self.min = []

    def push(self, value: int) -> None:
        self.st.append(value)
        self.min.append(value if not self.min or self.min[-1] > value else self.min[-1])

    def pop(self) -> None:
        self.st.pop()
        self.min.pop()

    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.min[-1]


# 很简单一个大根堆一个小根堆,左边的小根堆维护着中间值，当两侧大小相同时放到左侧，不相同的时候无脑加入右侧，每次加入是记得重新平衡
# 立刻弹出加入的堆的堆顶然后加入到另一侧维持两侧大小一定为小根堆大一个或者两个相同大小
class MedianFinder:
    def __init__(self):
        self.big_heap = []
        self.small_heap = []

    def addNum(self, num: int) -> None:
        if len(self.small_heap) == len(self.big_heap):
            heapq.heappush(self.small_heap, -heapq.heappushpop(self.big_heap, num))
        else:
            heapq.heappush(self.big_heap, -heapq.heappushpop(self.small_heap, -num))

    def findMedian(self) -> float:
        if len(self.small_heap) > len(self.big_heap):
            return -float(self.small_heap[0])
        return (-self.small_heap[0] + self.big_heap[0]) / 2


class Solution:
    # 先查询是否存在再存入值
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        rmap: dict[int, int] = {}
        for i, n in enumerate(nums):
            if target - n in rmap:
                return [rmap[target - n], i]
            rmap[nums[i]] = i

    # 注意语法的使用
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        rmap: dict[str, list[str]] = {}
        for s in strs:
            rmap.setdefault("".join(sorted(s)), []).append(s)
        return list(rmap.values())

    # 只知道单个队列队列初始节点即可，使用其 head - 1 判断是否在头部
    # 长度可以当增加的长度和最大值两个值的功能，由于单执行语句while可以当if来使用
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        rmax = 0
        for n in nums:
            if n - 1 in nums:
                continue
            length = 1
            while n + length in nums:
                length += 1
            rmax = max(rmax, length)
        return rmax

    # 快慢指针，慢指针为迭代i - 0的个数,一直迭代到第一个0的位置
    def moveZeroes(self, nums: list[int]) -> None:
        slow = 0
        for fast, n in enumerate(nums):
            if n != 0:
                nums[slow] = n
                slow += 1
        for i in range(slow, len(nums)):
            nums[i] = 0
        return nums

    # 从宽到窄，矮的一侧要继续往里移动，新的一根只有比之前一对都高才有可能变宽，这里为了简便一次只移动一次导致多算了几次面积
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        area = 0
        while left < right:
            area = max((right - left) * min(height[left], height[right]), area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return area

    # 先排序，从左到右是i，每个i都有left和right向中间靠近，小了放大，大了放小, 注意重复使用while去重
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res: list[list[int]] = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
                else:
                    left += 1

        return res

    # 接雨水，单调栈，维护一个递减的单调栈，弹出的值可以正好形成凹槽，while每次前面比现在矮小弹出一次
    # 还有俩做法
    def trap(self, height: list[int]) -> int:
        s = [0]
        res = 0
        for i, n in enumerate(height):
            while s and n > height[s[-1]]:
                mid = s.pop()
                if s:
                    w = i - s[-1] - 1
                    h = min(height[s[-1]], n) - height[mid]
                    res += w * h
            s.append(i)
        return res

    # 无重复字符的最长子串，用set来去重，慢指针一直清除到集合没有自己位置,别忘了加入自己
    def lengthOfLongestSubstring(self, s: str) -> int:
        tset = set()
        maxlen, slow = 0, 0
        for i in range(len(s)):
            while s[i] in tset:
                tset.remove(s[slow])
                slow += 1
            tset.add(s[i])
            maxlen = max(maxlen, i - slow + 1)
        return maxlen

    # s在窗口当中的的切片作为set和目标set比较，窗口大小始终为len(p),移动时收入和抛弃窗口当中的内容
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, m = len(s), len(p)
        res = []
        if m > n:
            return []
        target = [0] * 26
        window = [0] * 26
        for c in p:
            target[ord(c) - ord("a")] += 1
        for i, ch in enumerate(s):
            window[ord(ch) - ord("a")] += 1
            if i - m >= 0:
                window[ord(s[i - m]) - ord("a")] -= 1
            if window == target:
                res.append(i - m + 1)

        return res

    # 和为k的子数组
    # 注意这个题目要是连续的序列，使用前缀和的形式解出，两个前缀和的差是任意的子串
    def subarraySum(self, nums: list[int], k: int) -> int:
        mp = {0: 1}
        res = cur = 0
        for n in nums:
            cur += n
            res += mp.get(cur - k, 0)
            mp[cur] = mp.get(cur, 0) + 1
        return res

    # 滑动窗口最大值
    # 先检查左边的值有没有出界
    # while弹出比入栈的值小的值来维护单调队列
    # 窗口满了以后才开始计入结果
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq: deque[int] = deque()
        res: list[int] = []
        for i in range(len(nums)):
            while dq and dq[0] < i - k + 1:
                dq.popleft()
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res

    # 最小覆盖子串，使用数组接受，注意使用count表示需求的总数，需求数达到后左移
    # 需求只有当缺少这个数而且得到的才行
    # 这里的兜底必须写的不然会出问题
    # 不需要的数字的值恒为负数
    # 先右后左，count够了停下,当扔出左边界数字时记录最小值
    def minWindow(self, s: str, t: str) -> str:
        target = [0] * 256
        count = len(t)
        left = start = right = 0
        min_len = len(s) + 1
        for c in t:
            target[ord(c)] += 1
        while right < len(s):
            if target[ord(s[right])] > 0:
                count -= 1
            target[ord(s[right])] -= 1
            right += 1

            while count == 0:
                if right - left < min_len:
                    min_len = right - left
                    start = left
                target[ord(s[left])] += 1
                if target[ord(s[left])] > 0:
                    count += 1
                left += 1

        return s[start : start + min_len] if min_len <= len(s) else ""

    # 依旧前缀和，每次循环取最大最小值，做差即可
    def maxSubArray(self, nums: list[int]) -> int:
        max_num = nums[0]
        pr = [nums[0]] * len(nums)
        min_n = min(0, nums[0])  # 前缀和最小值的初值，0 代表空前缀
        for i, n in enumerate(nums[1:], 1):
            pr[i] = pr[i - 1] + n
            max_num = max(pr[i] - min_n, max_num)
            min_n = min(min_n, pr[i])
        return max_num

    # 先排序，每次合并只找右边界即可
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = []
        i = 0
        while i < len(intervals):
            l = 1
            max_right = intervals[i][1]
            while i + l < len(intervals) and max_right >= intervals[i + l][0]:
                l += 1
                max_right = max(max_right, intervals[i + l - 1][1])
            res.append([intervals[i][0], max_right])
            i += l
        return res

    # 死记硬背，全部翻转，k翻转，剩下的翻转
    def rotate(self, nums: list[int], k: int) -> None:

        def reverse_range(nums: list, l: int, r: int) -> None:
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l, r = l + 1, r - 1

        n = len(nums)
        k %= n
        reverse_range(nums, 0, n - 1)  # 整段翻
        reverse_range(nums, 0, k - 1)  # 前 k 个翻回来
        reverse_range(nums, k, n - 1)  # 后 n-k 个翻回来

    # 原是仨队列，前缀队列后缀队列，结果队列，但是可以统一放到结果队列里面，算一个O(1)的空间复杂度
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        head = 1
        tail = 1
        res: list[int] = [1] * len(nums)
        for i in range(len(nums) - 1):
            head: int = nums[i] * head
            tail: int = nums[len(nums) - 1 - i] * tail
            res[i + 1] = res[i + 1] * head
            res[len(nums) - 2 - i] = res[len(nums) - 2 - i] * tail

        return res

    # 答案不可能超出s的长度，因此结果在1-n当中，为了不引入额外的空间使用正负号原地标记
    def firstMissingPositive1(self, nums: list[int]) -> int:
        n: int = len(nums)
        # 负数转换为无效的数字
        for i in range(n):
            if nums[i] <= 0:
                nums[i] = n + 1

        # 将出现过的数字n对应的index_n-1标记为负数
        for num in nums:
            if 1 <= abs(num) <= n:
                nums[abs(num) - 1] = -abs(nums[abs(num) - 1])

        # 遍历index找到最小非负index
        for i in range(n):
            if nums[i] > 0:
                return i + 1

        return n + 1

    # 思路本质相同，但是节省空间使用位置移动的方式
    def firstMissingPositive2(self, nums: list[int]) -> int:
        n: int = len(nums)
        # 负数转换为无效的数字
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]

        # 遍历index找到数字没对应好的
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1

    # 将矩阵的首行和首列置0作为标记即可，注意标记过后直接遍历修改非首行内容防止污染标记，标记位最后处理
    def setZeroes(self, matrix: list[list[int]]) -> None:

        row_zero = False
        col_zero = False

        # 特殊处理首行的0是否存在进行标记
        for j in range(len(matrix[0])):
            if matrix[0][j] == 0:
                row_zero = True
                break

        # 特殊处理首列的0是否存在进行标记
        for i in range(len(matrix)):
            if matrix[i][0] == 0:
                col_zero = True
                break

        # 第一步找到0的位置
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # 第一步找到0的位置
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0

        if row_zero:
            for j in range(len(matrix[0])):
                matrix[0][j] = 0

        if col_zero:
            for i in range(len(matrix)):
                matrix[i][0] = 0

    # 按照圈来计数，没一圈矩阵的行和宽-2，起始点行列+1，边界条件复杂需要注意
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        r: list[int] = []
        m, n = len(matrix), len(matrix[0])
        round = 0

        while round < min(m, n) / 2:
            for j in range(round, n - round):
                r.append(matrix[round][j])

            for i in range(round + 1, m - round):
                r.append(matrix[i][n - round - 1])

            if m - 2 * round > 1:
                for j in range(n - round - 2, round - 1, -1):
                    r.append(matrix[m - round - 1][j])

            if n - 2 * round > 1:
                for i in range(m - round - 2, round, -1):
                    r.append(matrix[i][round])

            round += 1

    # 先转置后翻转
    def rotate(self, matrix: list[list[int]]) -> None:
        # 转置
        for i in range(len(matrix)):
            for j in range(i, len(matrix[0])):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for m in matrix:
            m.reverse()

    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        i = 0
        j = len(matrix[0]) - 1
        while True:
            n = matrix[i][j]
            if n == target:
                return True
            elif n < target:
                i += 1
            else:
                j -= 1
            if i >= len(matrix) or j < 0:
                return False

    # 路径和加起来是相同的 A + C + B = B + C + A 其中A为A链表，B为B链表，C为公共剩余部分
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:
        p = headA
        q = headB
        while p is not q:
            p = p.next if p is not None else headB
            q = q.next if q is not None else headA

        return p

    # 翻转链表，三个指针，4个步骤，先标记将丢失的指针(1)后直接改链(1)并转移(2)
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev

    # 细节很麻烦，思路很简单就是快指针走两步慢指针走一半，慢指针边走边翻转，最后慢指针和prev便利比对
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        prev = None
        while fast and fast.next:
            fast = fast.next.next

            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt

        if fast:
            slow = slow.next

        while prev and slow:
            if prev.val != slow.val:
                return False
            prev = prev.next
            slow = slow.next

        return True

    # 快指针不为空一直跑就行，相遇判断为环
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True
        return False

    # 因为在慢指针超越1圈前快指针走完两圈，因此慢指针不可能走完一圈，剩余路程到到环入口是初始节点到环入口差几圈，该圈数等于快指针走的圈数
    def detectCycle(self, head: ListNode | None) -> ListNode | None:
        fast = slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                fast = head
                while fast != slow:
                    fast = fast.next
                    slow = slow.next
                return slow
        return None

    # 标准的merge非常简单
    def mergeTwoLists(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:
        head = ListNode()
        p = head
        while list1 and list2:
            if list1.val < list2.val:
                p.next = list1
                list1 = list1.next
            else:
                p.next = list2
                list2 = list2.next
            p = p.next
        p.next = list1 if list1 else list2
        return head.next

    # 两数相加，留个进位一起判0循环加就完了
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:
        carry = 0
        p = head = ListNode()
        while l1 or l2 or carry:
            s = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            carry, d = divmod(s, 10)
            p.next = ListNode(d)
            p = p.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return head.next

    # 来个先走几步的节点就行，依旧水题，可能删掉头结点加个yum
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        fast = slow = yum = ListNode()
        yum.next = head
        while n:
            n -= 1
            fast = fast.next
        while fast.next:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next
        return yum.next

    # 两个一组翻转链表
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        p = yum = ListNode()
        yum.next = head
        while p.next and p.next.next:
            end = p.next.next
            p.next.next = end.next
            end.next = p.next
            p.next = end
            p = p.next.next
        return yum.next

    # 比较麻烦一步一步画图分析需要，先让一个指针跑n步(和删除类似)，然后将中间的链表翻转，随后跳转到之前标记的新的开头，这里就是之前开头的第二个节点
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        begin = end = yum = ListNode()
        yum.next = head
        for _ in range(k):
            end = end.next if end else None
        while end:
            next_begin = p = begin.next
            begin.next = end
            mid = p.next
            p.next = end.next
            while p != end:
                nxt = mid.next
                mid.next = p
                p = mid
                mid = nxt
            end = begin = next_begin
            for _ in range(k):
                end = end.next if end else None

        return yum.next

    # 深拷贝并维护关系，现实最优解是借助hash表，但是演示要求通过临时修改原链表完成，遍历三遍链表，第一遍复制第二遍改随机引用第三遍拆分
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        if not head:
            return None
        # 第一次遍历，复制一份
        p = head
        while p:
            nxt = p.next
            p.next = Node(p.val)
            p.next.next = nxt
            p = nxt

        # 标记开头
        res = head.next

        # 第二次遍历，注意处理随机关系
        p = head
        while p:
            p.next.random = p.random.next if p.random else None
            p = p.next.next

        p = head
        while p.next:
            nxt = p.next
            p.next = p.next.next if p.next else None
            p = nxt

        return res

    # 空间复杂度为1的归并链表排序
    def sortList(self, head: ListNode) -> ListNode:
        # 这里的归并操作都是语言的，自底向上的算法才能到O(1)
        def merge(head1: ListNode, head2: ListNode) -> ListNode:
            dummyHead = ListNode(0)
            temp, temp1, temp2 = dummyHead, head1, head2
            while temp1 and temp2:
                if temp1.val <= temp2.val:
                    temp.next = temp1
                    temp1 = temp1.next
                else:
                    temp.next = temp2
                    temp2 = temp2.next
                temp = temp.next
            if temp1:
                temp.next = temp1
            elif temp2:
                temp.next = temp2
            return dummyHead.next

        if not head:
            return head

        length = 0
        node = head
        while node:
            length += 1
            node = node.next

        dummyHead = ListNode(0, head)
        subLength = 1
        while subLength < length:
            prev, curr = dummyHead, dummyHead.next
            while curr:
                head1 = curr
                for _ in range(1, subLength):
                    if curr.next:
                        curr = curr.next
                    else:
                        break
                head2 = curr.next
                curr.next = None
                curr = head2

                for _ in range(1, subLength):
                    if curr and curr.next:
                        curr = curr.next
                    else:
                        break

                succ = None
                if curr:
                    succ = curr.next
                    curr.next = None

                merged = merge(head1, head2)
                prev.next = merged
                while prev.next:
                    prev = prev.next
                curr = succ
            subLength <<= 1

        return dummyHead.next

    # 总体思路，队列转换为堆，一直从头部拿数据放到dummy当中
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []

        for i, list in enumerate(lists):
            if not list:
                continue
            heapq.heappush(heap, (list.val, i, list))
        # 根据m找到最小的值的位置然后初始化dummy进行排序
        dummy = ListNode()
        head = dummy
        while heap:
            _, i, list_head = heapq.heappop(heap)
            if not list_head:
                continue
            head.next = list_head
            list_head = list_head.next
            if list_head:
                heapq.heappush(heap, (list_head.val, i, list_head))
            head = head.next
        return dummy.next

    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        def inorder(res: list, root: TreeNode):
            if not root:
                return
            inorder(res, root.left)
            res.append(root.val)
            inorder(res, root.right)

        res = []
        inorder(res, root)
        return res

    def maxDepth(self, root: TreeNode | None) -> int:
        return (
            max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1 if root else 0
        )

    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

    # 比较本节点，传递的是可能会成功的节点
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return

        def isSy(left: TreeNode, right: TreeNode) -> bool:
            if not left and not right:
                return True
            elif (left and not right) or (right and not left):
                return False

            return (
                left.val == right.val
                and isSy(left.left, right.right)
                and isSy(left.right, right.left)
            )

        return isSy(root.left, root.right)

    # 边遍历b边计数，使用m[0]接受，别忘了不要重复递归
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        def meas(m: list[int], root: TreeNode):
            if not root:
                return 0
            left_l = meas(m, root.left)
            left_r = meas(m, root.right)
            m[0] = max(m[0], left_l + left_r)
            return max(left_l, left_r) + 1

        m = [0]
        meas(m, root)
        return m[0]

    # 需要一个临时的队列在每次迭代时放入下一层的，然后直接修改引用即可，别忘了判断是否为空
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        q1: deque[TreeNode] = collections.deque()
        res: list[list[int]] = []
        if root:
            q1.append(root)
        # 一口气当前q所有的数据，并将新的数据放到下一个队列当中
        while q1:
            t: list[int] = []
            q2 = collections.deque()
            while q1:
                cur = q1.popleft()
                t.append(cur.val)
                if cur.left:
                    q2.append(cur.left)
                if cur.right:
                    q2.append(cur.right)

            res.append(t)
            q1 = q2
        return res

    # 首先是别忘了切片的上下界，其次别忘了中止条件
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        if not nums:
            return None
        l = len(nums)
        mid = l // 2
        root = TreeNode(nums[l // 2])
        root.left = self.sortedArrayToBST(nums[:mid])
        root.right = self.sortedArrayToBST(nums[mid + 1 :])
        return root

    # 内嵌一个递归，记的把范围也传上
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(node: TreeNode | None, low: int, high: int) -> bool:
            if not node:
                return True

            if not (low < node.val < high):
                return False

            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

        return dfs(root, -(1 << 32), 1 << 32)

    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack = []
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            k -= 1
            if k == 0:
                return root.val
            root = root.right

    # 层遍历
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        q: deque[TreeNode] = deque()
        res: list[TreeNode] = []
        if root:
            q.append(root)
        while q:
            line: deque[TreeNode] = deque()
            while q:
                cur = q.popleft()
                if len(q) == 0:
                    res.append(cur.val)
                if cur.left:
                    line.append(cur.left)
                if cur.right:
                    line.append(cur.right)
            q = line
        return res

    # 空间O1的算法，不断的将左子树的最右节点后面改为根节点的右节点
    def flatten(self, root: TreeNode | None) -> None:
        tmp = root
        while tmp:
            # 这是左节点，可能为空
            left = tmp.left

            # 左节点的最右节点，left节点为空的时候为空
            cur = left
            while cur and cur.right:
                cur = cur.right

            # 若不为空进行位置的切换
            if cur:
                cur.right = tmp.right
                tmp.right = left
                tmp.left = None

            # 完成这一轮以后当前节点变为右节点
            tmp = tmp.right
        return root

    # 经典的先序和中序构造，root的左节点递归，右节点递归，使用map取index以及使用迭代器简化麻烦的preorder传参
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pos = {val: i for i, val in enumerate(inorder)}
        pre_iter = iter(preorder)

        def dfs(start: int, end: int) -> TreeNode | None:
            if start > end:
                return None
            val = next(pre_iter)
            mid = pos[val]
            root = TreeNode(val)
            root.left = dfs(start, mid - 1)
            root.right = dfs(mid + 1, end)
            return root

        return dfs(0, len(inorder) - 1)

    # 回溯，前缀和
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        # 这个记载的是当前路径的前缀和出现的次数
        cnt: dict[int, int] = collections.defaultdict(int)
        cnt[0] = 1

        def dfs(node: TreeNode | None, this_sum: int) -> int:
            if not node:
                return 0

            this_sum += node.val
            # 这个做差就是判断之前有没有子数组满足这个结果
            ans = cnt[this_sum - targetSum]
            # 回溯准备
            cnt[this_sum] += 1
            ans += dfs(node.left, this_sum)
            ans += dfs(node.right, this_sum)
            cnt[this_sum] -= 1

            return ans

        return dfs(root, 0)

    # 最近公共祖先，六行标准答案，很好背诵，汇报的主体推荐为节点本身
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        if not root or root is p or root is q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root

        return left or right

    # 最大和，这个hard题不难和最长直径差不多，左侧右侧可以小于0不取，每次递归尝试更新最大值，向上只传递一条路径的最大值
    def maxPathSum(self, root: TreeNode | None) -> int:
        m = [-(1 << 32)]

        def helper(root) -> int:
            if root is None:
                return 0
            left = max(helper(root.left), 0)
            right = max(helper(root.right), 0)
            m[0] = max(m[0], left + right + root.val)
            return max(left, right) + root.val

        helper(root)
        return m[0]

    # 遍历1到将整个岛屿dfs改为-1
    def numIslands(self, grid: list[list[str]]) -> int:
        r = 0

        def helper(grid: list[list[str]], i, j):
            if not 0 <= i < len(grid) or not 0 <= j < len(grid[0]) or grid[i][j] != "1":
                return
            grid[i][j] = "-1"
            helper(grid, i + 1, j)
            helper(grid, i - 1, j)
            helper(grid, i, j + 1)
            helper(grid, i, j - 1)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    helper(grid, i, j)
                    r += 1

        return r

    # bfs,新鲜数量标记一下，t不要多+1，开始第一轮取出时事件为0，如果没有就不进循环了，还要加个fresh判断条件
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q: deque[tuple[int, int]] = collections.deque()
        m, n = len(grid), len(grid[0])
        fresh = 0
        for i in range(m):
            for j in range(n):
                # 橘子腐烂入队列
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    fresh += 1
        t = 0
        while q and fresh > 0:
            q_t: deque[(int, int)] = collections.deque()
            while q:
                (i, j) = q.popleft()

                for i_index, j_index in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    if (
                        0 <= i + i_index < m
                        and 0 <= j + j_index < n
                        and grid[i + i_index][j + j_index] == 1
                    ):
                        grid[i + i_index][j + j_index] = 2
                        fresh -= 1
                        q_t.append((i + i_index, j + j_index))
            t += 1
            q = q_t

        return t if fresh == 0 else -1

    # bfs，拓扑排序，先找到没有被引用的课程，好复杂，画图慢慢想
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # 建立邻接表，这个需要的是选择和needs的table
        table: list[list[int]] = [[] for _ in range(numCourses)]
        # 计数数组，计算被需要的次数,index作为被需要者
        needs: list[int] = [0] * numCourses

        # 先找到不被任何课程需要的课程，也就是在choose当中出现但是在need当中没有出现的
        for choose, need in prerequisites:
            table[choose].append(need)
            needs[need] += 1

        l1: list[int] = [
            need for need, chooose_num in enumerate(needs) if chooose_num == 0
        ]

        # 现在找到了start,使用dfs
        while l1:
            l2 = []
            for i in l1:
                numCourses -= 1
                for nxt in table[i]:
                    needs[nxt] -= 1
                    if needs[nxt] == 0:
                        l2.append(nxt)
            l1 = l2
        return numCourses == 0

    # 回溯的内容，首先记录路径，判断路径走了没
    # 声明path，确认入参，确认终止条件，循环遍历，判断是否已经走过，走过就continue，没走过就加入path，递归回溯，回溯后pop
    def permute(self, nums: list[int]) -> list[list[int]]:
        path = []
        res = []
        maxlen = len(nums)

        def backtracing() -> None:
            if len(path) == maxlen:
                res.append(path.copy())
                return
            for i in range(maxlen):
                if nums[i] in path:
                    continue
                path.append(nums[i])
                backtracing()
                path.pop()

        backtracing()
        return res

    # 与上一题不同的是加上了个start参数,终止条件发生了变化
    def subsets(self, nums: list[int]) -> list[list[int]]:
        path = []
        res = []
        maxlen = len(nums)

        def backtracing(start: int) -> None:
            res.append(path.copy())
            if len(path) == maxlen:
                return
            for i in range(start, maxlen):
                path.append(nums[i])
                backtracing(i + 1)
                path.pop()

        backtracing(0)
        return res

    def letterCombinations(self, digits: str) -> list[str]:
        res = []
        m = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        # 入参需要数字字符对照表，需要当前的数字
        def backtracing(path: str, index: int) -> None:
            if len(path) == len(digits):
                res.append(path)
                return
            # 每个数字迭代一次
            for c in m[digits[index]]:
                backtracing(path + c, index + 1)

        backtracing("", 0)
        return res

    # 与顺序无关的传递i进行剪枝
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        path: list[int] = []
        res = []

        def backtracing(start: int):
            if sum(path) == target:
                res.append(path.copy())
                return
            elif sum(path) > target:
                return

            for i in range(start, len(candidates)):
                path.append(candidates[i])
                backtracing(i)
                path.pop()

        backtracing(0)
        return res

    # 先构建dp子串表，在回溯的运行顺序时内回文串永远是先得出结果的，可以在回溯时填dp表，此外这是无顺序的因此从start开始便利
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        res = []
        path = []
        for i in range(n):
            dp[i][i] = True

        def backtracing(start: int):
            nonlocal s
            if start == n:
                res.append(path[:])
                return
            for i in range(start, n):
                if (i - start <= 2 or dp[start + 1][i - 1]) and s[start] == s[i]:
                    dp[start][i] = True
                    path.append(s[start : i + 1])
                    backtracing(i + 1)
                    path.pop()

        backtracing(0)
        return res

    # 超级经典的N皇后问题，思路上其实并不困难关键是对角线可以用坐标差和判断重复
    def solveNQueens(self, n: int) -> list[list[str]]:
        # 生成我们的棋盘
        table = ["." * n for _ in range(n)]
        row = [False] * n
        res = []
        # 主对角线和副对角线，n皇后的对角线i - j和i + j相同的时候我们发现是在一个对角线上的，因此只需要记录这些值是否存在即可！
        diag1 = [False] * (2 * n - 1)  # i - j:1-n..n-1 使用时需要集体+n-1
        diag2 = [False] * (2 * n - 1)  # i + j:0..2n-2

        # 我发现关键是皇后的位置如何高效的传递给下一行，实际上我们直接使用两个list就可以直接传递下去，因此递归需要一个数组
        # 行是依次的因此无需判断，列用个line记录下就行
        def backtracing(line_num: int):
            if line_num == n:
                res.append(table.copy())
                return
            for i in range(n):
                if diag1[line_num - i + n - 1] or diag2[line_num + i] or row[i]:
                    continue
                table[line_num] = "." * i + "Q" + "." * (n - i - 1)
                diag1[line_num - i + n - 1] = True
                diag2[line_num + i] = True
                row[i] = True
                backtracing(line_num + 1)
                diag1[line_num - i + n - 1] = False
                diag2[line_num + i] = False
                row[i] = False

        backtracing(0)
        return res

    # 边界情况只能死记硬背，首位都要在真的节点上，折半时left + (ight - left)//2，while循环带等于，不相等时带偏移，返回start
    def searchInsert(self, nums: list[int], target: int) -> int:
        start = -1
        end = len(nums)
        while start < end:
            mid = (start + end) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                start = mid
            else:
                end = mid

        return start

    # 同第一题
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n: int = len(matrix[0])
        start = -1
        end = m * n
        while start < end:
            mid = (start + end) // 2
            if matrix[mid // n][mid % n] == target:
                return True
            elif matrix[mid // n][mid % n] > target:
                end = mid
            else:
                start = mid
        return False

    # 记住红蓝染色法，-1 n的索引,满足条件1指向，满足条件2指向，如果题目稍复杂可以分开构造两个二分查找
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def helper(t: int) -> int:
            l, r = -1, len(nums)
            while l < r:
                mid = (l + r) // 2
                if nums[mid] < t:
                    l = mid
                else:
                    r = mid
            return r

        left = helper(target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        return [left, helper(target + 1) - 1]

    # 红蓝染色法，右侧染色的条件，如果目标在左边递增的，那么当target < mid < end才行，如果在左侧递减的位置，那么在 target <= mid <= end
    def search(self, nums: list[int], target: int) -> int:
        end = nums[-1]
        l, r = -1, len(nums)
        while l + 1 < r:
            mid = (l + r) // 2
            # 染蓝条件：mid 在 target 右边（含 target 本身）
            if (
                (nums[mid] <= end and nums[mid] >= target)
                if target <= end
                else (nums[mid] <= end or nums[mid] >= target)
            ):
                r = mid
            else:
                l = mid
        return r if r < len(nums) and nums[r] == target else -1

    # 旋转数组的最小值
    def findMin(self, nums: list[int]) -> int:
        end = nums[-1]
        l, r = -1, len(nums)
        while l + 1 < r:
            mid = (l + r) // 2
            print(f"l is {l} and r is {r} mid is {mid} nums[mid] is {nums[mid]}")
            if nums[mid] <= end:
                r = mid
            else:
                l = mid
        return nums[r] if r < len(nums) else -1

    # 这个题目红蓝染色做不出来，需要切分判断左最大和右最小是否满足条件,修改中间划分的数量可以做到前k个排序的数量
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # 确保nums1最短
        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1
        m = len(nums1)
        n = len(nums2)
        total = m + n
        l, r = -1, m + 1

        while l + 1 < r:
            mid = (l + r) // 2
            l1 = mid - 1
            r1 = mid
            l2 = total // 2 - 2 - l1
            r2 = l2 + 1

            left1 = nums1[l1] if l1 >= 0 else -inf
            right1 = nums1[r1] if r1 < m else inf
            left2 = nums2[l2] if l2 >= 0 else -inf
            right2 = nums2[r2] if r2 < n else inf

            if left1 <= right2 and left2 <= right1:
                return (
                    min(right1, right2)
                    if total % 2 == 1
                    else (max(left1, left2) + min(right1, right2)) / 2
                )
            elif left1 <= right2:
                l = mid
            else:
                r = mid

        return -1.0

    def isValid(self, s: str) -> bool:
        st = []
        pair = {"{": "}", "(": ")", "[": "]"}
        for ch in s:
            if st and st[-1] in pair and ch == pair[st[-1]]:
                st.pop()
                continue
            st.append(ch)
        return len(st) == 0

    # 注意数字别搞错
    def decodeString(self, s: str) -> str:
        st: list[str] = []
        for ch in s:
            if ch != "]":
                st.append(ch)
                continue

            sub = ""
            while st[-1] != "[":
                sub = st.pop() + sub
            st.pop()

            num = ""

            while st and st[-1].isdigit():
                num = st.pop() + num

            st.append(sub * int(num))

        return "".join(st)

    # 维护一个单调递减的栈，存入所在的索引
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = [0] * len(temperatures)
        st = []
        for i, t in enumerate(temperatures):
            while st and t > temperatures[st[-1]]:
                cur = st.pop()
                ans[cur] = i - cur
            st.append(i)
        return ans

    # 和上个题目结构几乎完全一样，维护单调递增的序列
    def largestRectangleArea(self, heights: list[int]) -> int:
        ans = 0
        st = []
        heights = [0] + heights + [0]
        for i, h in enumerate[int](heights):
            while st and h < heights[st[-1]]:
                cur = st.pop()
                ans = max(ans, heights[cur] * (i - st[-1] - 1))
            st.append(i)
        return ans

    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = [-x for x in nums]
        heapq.heapify(heap)
        return [-heapq.heappop(heap) for _ in range(k)][-1]

    # 统计一遍词频，然后反着插入拿最大的几个,最重要的是这个counter和most这俩可以大幅压缩行数
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        return [num for num, _ in Counter(nums).most_common(k)]

    # 遍历过程当中找到当前的最小值，每次往前继续遍历知道最大值的多是
    def maxProfit(self, prices: list[int]) -> int:
        m = 1 << 31
        res = 0
        for price in prices:
            m = min(m, price)
            res = max(price - m, res)
        return res

    # 遍历的过程当中知道能最远距离，判断现在的位置是否大于之前计算的最远距离
    def canJump(self, nums: list[int]) -> bool:
        farthest = 0
        for i, num in enumerate(nums):
            if i > farthest:
                return False
            farthest = max(num + i, farthest)
        return True

    # 相当于比上一个题目多了一个维度，除了要记住未来的最远位置，还要每次到达特定位置进行更新，这次的更新都是当前搜索出的最远的位置
    # 当下次进行更新时，这次更新已经收集了整个区间的最远距离，那这将会是合适的距离
    def jump(self, nums: list[int]) -> int:
        farthest = 0
        cur_end = 0
        step = 0
        for i in range(len(nums) - 1):
            farthest = max(nums[i] + i, farthest)
            if i == cur_end:
                cur_end = farthest
                step += 1
        return step

    # 看清题目，要的是让相同的字符只出现在一个子串里面，先记录最后位置，那么这个题转换为上一个题目
    def partitionLabels(self, s: str) -> list[int]:
        res = []
        last = {ch: i for i, ch in enumerate(s)}
        start = end = 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                res.append(end - start + 1)
                start = i + 1
        return res

    # 令dp为这级的台阶走的方法数
    # if dp[n] = dp[n - 1] + dp[n - 2]
    # 可以通过滑动窗口让空间复杂度变为1，但是我懒得做了
    def climbStairs(self, n: int) -> int:
        dp = [0] * n
        for i in range(n):
            if i == 0:
                dp[i] = 1
            elif i == 1:
                dp[i] = 2
            else:
                dp[i] = dp[i - 1] + dp[i - 2]
        return dp[-1] if n > 0 else 0

    # 杨辉三角，感觉挺繁复的一个题目，保留这上一层的结果，使用二维dp可以比较优雅的做出
    # dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
    def generate(self, numRows: int) -> list[list[int]]:
        dp = [[1] * (n + 1) for n in range(numRows)]
        for i in range(2, numRows):
            for j in range(1, i):
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
        return dp

    # 当我偷窃第i家时，最高获得的金额是我偷上上家时的最大金额，
    # 因为如果上上上家金额比上上家大那么上上家就不是最大金额了当然可能上一家的最大金额比这里大
    # 那么这里的最大金额是上一家的金额
    # dp[i] = max(nums[i] + dp[i - 2], dp[i - 1])
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        dp = [nums[0]] * len(nums)
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp[i] = max(nums[i] + dp[i - 2], dp[i - 1])

        return dp[-1]

    # 将数字拆成完全平方数
    # 我们需要思考完全平方数之前的关联，使用dp[i] = min(dp[i - j * j], i^2 < i) + 1
    def numSquares(self, n: int) -> int:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            j = 1
            sq = i
            while j * j <= i:
                sq = min(dp[i - j * j], sq)
                j += 1
            dp[i] = sq + 1
        return dp[n]

    # 和上个题一模一样几乎，从平方变为在coins里了
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if i >= coin:
                    dp[i] = min(dp[i - coin] + 1, dp[i])
        return dp[amount] if dp[amount] < amount + 1 else -1

    # 单词拆分，这里我们还是以单词的长度为dp，因为我们只要求是否能拼出
    # 很显然，对于 if s[i - s..i] in wordDict: dp[i] = d[i - s]
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True
        for i in range(1, len(s) + 1):
            for word in wordDict:
                if (
                    i >= len(word)
                    and dp[i - len(word)] == True
                    and word == s[i - len(word) : i]
                ):
                    dp[i] = True
                    break

        return dp[len(s)]

    # 这个dp的意思是当前所有这个长度的最子序列当中，末尾最小的是什么，结果等于数组长度
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = []
        for n in nums:
            length = bisect_left(dp, n)
            if length == len(dp):
                dp.append(n)
            else:
                dp[length] = n
        return len(dp)

    # 找到最大的非空连续子数组
    # 同时保存最大最小的值，负数乘以最小，正数乘以最大
    def maxProduct(self, nums: list[int]) -> int:
        dp1 = [0] * len(nums)
        dp2 = [0] * len(nums)
        dp1[0] = nums[0]
        dp2[0] = nums[0]
        for i in range(1, len(nums)):
            dp1[i] = max(nums[i] * dp1[i - 1], nums[i], nums[i] * dp2[i - 1])
            dp2[i] = min(nums[i] * dp2[i - 1], nums[i], nums[i] * dp1[i - 1])

        return max(dp1)

    # 这是01dp，这里揭示了背包dp本身其实是二维dp，每个物品其实都是数组的一个值，由于不能重复使用，因此我们反着遍历
    def canPartition(self, nums: list[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False
        half = sum(nums) // 2
        dp = [False] * (half + 1)
        dp[0] = True
        for num in nums:
            for i in range(half, num - 1, -1):
                if dp[i - num]:
                    dp[i] = True
            if dp[half]:  # 一旦凑出 half 直接提前结束
                return True
        return dp[half]

    # 别忘了加上探出的左侧的区域前面已经连续的，然后就是dp公式，这个题目不难
    def longestValidParentheses(self, s: str) -> int:
        dp = [0] * len(s)
        for i in range(1, len(s)):
            if s[i] == ")":
                j = i - dp[i - 1] - 1
                if j >= 0 and s[j] == "(":
                    dp[i] = (dp[j - 1] if j > 0 else 0) + dp[i - 1] + 2
        return max(dp, default=0)

    # 非常简单的题目，只需要给每个格子把可能的情况列出即可
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        # 首先第一行和第一列一定是1，先初始化
        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        return dp[m - 1][n - 1]

    # 和上一题几乎一样，也超级简单的题目
    def minPathSum(self, grid: list[list[int]]) -> int:
        dp = [row[:] for row in grid]
        for i in range(len(dp)):
            for j in range(len(dp[0])):
                if i == 0 and j > 0:
                    dp[0][j] += dp[0][j - 1]
                elif j == 0 and i > 0:
                    dp[i][0] += dp[i - 1][0]
                elif i > 0 and j > 0:
                    dp[i][j] += min(dp[i - 1][j], dp[i][j - 1])
        return dp[-1][-1]

    # 别搞错遍历顺序，从右下角开始，这个dp方法时间空间复杂度双高，dp为简单的中间推两边
    def longestPalindrome(self, s: str) -> str:
        dp = [[False] * len(s) for _ in range(len(s))]
        maxlen = 1
        start = end = 0

        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    if j - i + 1 > maxlen:
                        maxlen = j - i + 1
                        start, end = i, j
        return s[start : end + 1]

    # 记住dp条件是左上角转移和上下最大的转移，然后就是需要0打头防止作为防呆区域
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0] * (len(text2) + 1) for _ in range(len(text1) + 1)]
        for i in range(1, len(text1) + 1):
            for j in range(1, len(text2) + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[-1][-1]

    # 编辑距离，挨个比对字符的编辑距离，取最小,依旧别忘了0开头的防呆设计，然后dp是相同时取左上角，不同时三相最小 + 1
    # 特别的，相同时dp[i][j]的值和上下没关系，你都把相同的值给去掉了
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[0] * (len(word2) + 1) for _ in range(len(word1) + 1)]
        for i in range(len(word1) + 1):
            dp[i][0] = i
        for j in range(len(word2) + 1):
            dp[0][j] = j
        for i in range(1, len(word1) + 1):
            for j in range(1, len(word2) + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                elif word1[i - 1] != word2[j - 1]:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
        return dp[-1][-1]

    # 单个数字是位运算 a^a=0 a^0=a
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for num in nums:
            res = res ^ num
        return res

    # 多数元素，所有不同的元素一换一，赢得肯定是占比多的
    def majorityElement(self, nums: list[int]) -> int:
        cur = [nums[0], 1]
        for i in range(1, len(nums)):
            if cur[0] == nums[i]:
                cur[1] += 1
            else:
                if cur[1] == 0:
                    cur[0] = nums[i]
                    cur[1] += 1
                else:
                    cur[1] -= 1
        return cur[0]

    # 这个可以是普通的三色棋问题，我们使用二次扫描快速做出
    def sortColors(self, nums: list[int]) -> None:
        r, w, b = 0, 0, 0
        for num in nums:
            if num == 0:
                r += 1
            if num == 1:
                w += 1
            if num == 2:
                b += 1
        for i in range(len(nums)):
            if 0 <= i < r:
                nums[i] = 0
            if r <= i < r + w:
                nums[i] = 1
            if r + w <= i:
                nums[i] = 2

    # 首先从右往左找到不增点，然后将从右往左的且比他大的值做交换，并翻转剩下内容
    # 使用while标记索引老老实实算，不要乱搞别的
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)

        cur = n - 2
        while cur >= 0 and nums[cur] >= nums[cur + 1]:
            cur -= 1

        if cur >= 0:
            sw = n - 1
            while nums[sw] <= nums[cur]:
                sw -= 1
            nums[sw], nums[cur] = nums[cur], nums[sw]

        l, r = cur + 1, n - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1

    # 数组看作静态链表,解法是环形链表
    def findDuplicate(self, nums: list[int]) -> int:
        slow = fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                slow = 0
                while slow != fast:
                    slow = nums[slow]
                    fast = nums[fast]
                break
        return slow

    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        left = 0

        def backtracing(path: str):
            nonlocal left
            if left > n:
                return
            if len(path) == 2 * n:
                if left == 0:
                    res.append(path)
                return
            for ch in ["(",")"]:
                if ch == ")" and left <= 0:
                    continue
                if ch == "(":
                    left += 1
                else :
                    left -= 1
                backtracing(path + ch)
                if ch == "(":
                    left -= 1
                else :
                    left += 1
        backtracing("")
        return res
    #总体思路是直接dfs搜就行
    def exist(self, board: list[list[str]], word: str) -> bool:
        length = 0
        res = False
        def backtracing(p: list[int]):
            nonlocal length
            nonlocal res
            if res :
                return
            if board[p[0]][p[1]] != word[length]:
                return
            if length == len(word) - 1:
                res = True
                return

            tmp = board[p[0]][p[1]]

            board[p[0]][p[1]] = "#"
            for i,j in [(p[0],p[1] + 1),(p[0],p[1] - 1),(p[0] + 1,p[1]),(p[0] - 1,p[1])]:
                if not 0 <= i < len(board) or not 0 <= j < len(board[0]) or board[i][j] == "#":
                    continue
                length += 1
                backtracing([i,j])
                length -= 1
            board[p[0]][p[1]] = tmp

        for i in range(len(board)):
            for j in range(len(board[0])):
                # 找到队头
                if board[i][j] == word[0]:
                    backtracing([i,j])
        return res
