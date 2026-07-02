<template>
  <div class="space-y-6">
    <!-- KPI Cards Row -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <KPICard
        title="Total Revenue"
        :value="`$${formatNumber(data.total_revenue)}`"
        icon="💰"
        :change="12.5"
        color="green"
      />
      <KPICard
        title="Total Transactions"
        :value="formatNumber(data.total_transactions)"
        icon="🛒"
        :change="8.2"
        color="blue"
      />
      <KPICard
        title="Average Rating"
        :value="data.average_rating.toFixed(2)"
        icon="⭐"
        :change="-2.4"
        color="yellow"
      />
      <KPICard
        title="Best Product"
        :value="topProduct"
        icon="📦"
        color="purple"
      />
    </div>

    <!-- Main Charts Row - 2 columns -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Sales by City -->
      <ChartCard title="Sales by City">
        <BarChart
          :chartData="cityChartData"
          :options="chartOptions"
        />
      </ChartCard>

      <!-- Sales by Product Line -->
      <ChartCard title="Sales by Product Line">
        <BarChart
          :chartData="productChartData"
          :options="chartOptions"
        />
      </ChartCard>
    </div>

    <!-- Secondary Row - Payment Methods + Stats -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Payment Methods Chart -->
      <div class="lg:col-span-1">
        <ChartCard title="Payment Methods">
          <PieChart
            :chartData="paymentChartData"
            :options="pieChartOptions"
          />
        </ChartCard>
      </div>

      <!-- Quick Stats Cards -->
      <div class="lg:col-span-2 grid grid-cols-2 gap-6">
        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div class="flex items-center justify-between mb-4">
            <h4 class="text-sm font-medium text-gray-500">Top City</h4>
            <span class="text-2xl">🏆</span>
          </div>
          <p class="text-2xl font-bold text-gray-900">{{ topCity }}</p>
          <p class="text-sm text-gray-500 mt-1">${{ formatNumber(topCityRevenue) }}</p>
        </div>

        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div class="flex items-center justify-between mb-4">
            <h4 class="text-sm font-medium text-gray-500">Top Product</h4>
            <span class="text-2xl">📦</span>
          </div>
          <p class="text-2xl font-bold text-gray-900">{{ topProduct }}</p>
          <p class="text-sm text-gray-500 mt-1">${{ formatNumber(topProductRevenue) }}</p>
        </div>

        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div class="flex items-center justify-between mb-4">
            <h4 class="text-sm font-medium text-gray-500">Avg Transaction</h4>
            <span class="text-2xl">📊</span>
          </div>
          <p class="text-2xl font-bold text-gray-900">${{ avgTransaction }}</p>
          <p class="text-sm text-gray-500 mt-1">per order</p>
        </div>

        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div class="flex items-center justify-between mb-4">
            <h4 class="text-sm font-medium text-gray-500">Most Used</h4>
            <span class="text-2xl">💳</span>
          </div>
          <p class="text-2xl font-bold text-gray-900">{{ mostUsedPayment }}</p>
          <p class="text-sm text-gray-500 mt-1">{{ mostUsedPaymentCount }} times</p>
        </div>
      </div>
    </div>

    <!-- Data Table Full Width -->
    <DataTable :data="data.dataset_preview" />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import KPICard from './KPICard.vue'
import ChartCard from './ChartCard.vue'
import BarChart from './charts/BarChart.vue'
import PieChart from './charts/PieChart.vue'
import DataTable from './DataTable.vue'

const props = defineProps({
  data: Object
})

const formatNumber = (num) => {
  return new Intl.NumberFormat('en-US').format(Math.round(num))
}

// Top performers
const topCity = computed(() => {
  const cities = Object.entries(props.data.sales_by_city)
  if (cities.length === 0) return '-'
  const sorted = cities.sort((a, b) => b[1] - a[1])
  return sorted[0][0]
})

const topCityRevenue = computed(() => {
  const cities = Object.entries(props.data.sales_by_city)
  if (cities.length === 0) return 0
  const sorted = cities.sort((a, b) => b[1] - a[1])
  return sorted[0][1]
})

const topProduct = computed(() => {
  const products = Object.entries(props.data.sales_by_product_line)
  if (products.length === 0) return '-'
  const sorted = products.sort((a, b) => b[1] - a[1])
  return sorted[0][0]
})

const topProductRevenue = computed(() => {
  const products = Object.entries(props.data.sales_by_product_line)
  if (products.length === 0) return 0
  const sorted = products.sort((a, b) => b[1] - a[1])
  return sorted[0][1]
})

const avgTransaction = computed(() => {
  if (props.data.total_transactions === 0) return '0'
  const avg = props.data.total_revenue / props.data.total_transactions
  return formatNumber(avg)
})

const mostUsedPayment = computed(() => {
  const payments = Object.entries(props.data.payment_methods)
  if (payments.length === 0) return '-'
  const sorted = payments.sort((a, b) => b[1] - a[1])
  return sorted[0][0]
})

const mostUsedPaymentCount = computed(() => {
  const payments = Object.entries(props.data.payment_methods)
  if (payments.length === 0) return 0
  const sorted = payments.sort((a, b) => b[1] - a[1])
  return sorted[0][1]
})

// City Chart Data
const cityChartData = computed(() => ({
  labels: Object.keys(props.data.sales_by_city),
  datasets: [{
    label: 'Sales ($)',
    data: Object.values(props.data.sales_by_city),
    backgroundColor: 'rgba(59, 130, 246, 0.8)',
    borderColor: 'rgb(59, 130, 246)',
    borderWidth: 1,
    borderRadius: 4
  }]
}))

// Product Chart Data
const productChartData = computed(() => ({
  labels: Object.keys(props.data.sales_by_product_line),
  datasets: [{
    label: 'Sales ($)',
    data: Object.values(props.data.sales_by_product_line),
    backgroundColor: 'rgba(16, 185, 129, 0.8)',
    borderColor: 'rgb(16, 185, 129)',
    borderWidth: 1,
    borderRadius: 4
  }]
}))

// Payment Chart Data
const paymentChartData = computed(() => ({
  labels: Object.keys(props.data.payment_methods),
  datasets: [{
    label: 'Payment Methods',
    data: Object.values(props.data.payment_methods),
    backgroundColor: [
      'rgba(239, 68, 68, 0.8)',
      'rgba(234, 179, 8, 0.8)',
      'rgba(168, 85, 247, 0.8)',
    ],
    borderColor: [
      'rgb(239, 68, 68)',
      'rgb(234, 179, 8)',
      'rgb(168, 85, 247)',
    ],
    borderWidth: 2
  }]
}))

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false
    },
    tooltip: {
      backgroundColor: 'rgba(0, 0, 0, 0.8)',
      padding: 12,
      borderRadius: 8,
      titleFont: {
        size: 14
      },
      bodyFont: {
        size: 13
      }
    }
  },
  scales: {
    y: {
      beginAtZero: true,
      grid: {
        color: 'rgba(0, 0, 0, 0.05)'
      },
      ticks: {
        callback: function(value) {
          return '$' + value.toLocaleString()
        }
      }
    },
    x: {
      grid: {
        display: false
      }
    }
  }
}

const pieChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'bottom',
      labels: {
        padding: 15,
        font: {
          size: 12
        },
        usePointStyle: true,
        pointStyle: 'circle'
      }
    },
    tooltip: {
      backgroundColor: 'rgba(0, 0, 0, 0.8)',
      padding: 12,
      borderRadius: 8,
      callbacks: {
        label: function(context) {
          const label = context.label || ''
          const value = context.parsed || 0
          const total = context.dataset.data.reduce((a, b) => a + b, 0)
          const percentage = ((value / total) * 100).toFixed(1)
          return `${label}: ${value} (${percentage}%)`
        }
      }
    }
  }
}
</script>
