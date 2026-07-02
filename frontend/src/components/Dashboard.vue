<template>
  <div class="space-y-6">
    <!-- KPI Cards -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <KPICard
        title="Total Revenue"
        :value="`$${formatNumber(data.total_revenue)}`"
        icon="💰"
        color="green"
      />
      <KPICard
        title="Total Transactions"
        :value="formatNumber(data.total_transactions)"
        icon="🛒"
        color="blue"
      />
      <KPICard
        title="Average Rating"
        :value="data.average_rating.toFixed(2)"
        icon="⭐"
        color="yellow"
      />
    </div>

    <!-- Charts Row 1 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <ChartCard title="Sales by City">
        <BarChart
          :chartData="cityChartData"
          :options="chartOptions"
        />
      </ChartCard>

      <ChartCard title="Payment Methods">
        <PieChart
          :chartData="paymentChartData"
          :options="pieChartOptions"
        />
      </ChartCard>
    </div>

    <!-- Charts Row 2 -->
    <div class="grid grid-cols-1">
      <ChartCard title="Sales by Product Line">
        <BarChart
          :chartData="productChartData"
          :options="chartOptions"
        />
      </ChartCard>
    </div>

    <!-- Data Table -->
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

// City Chart Data
const cityChartData = computed(() => ({
  labels: Object.keys(props.data.sales_by_city),
  datasets: [{
    label: 'Sales by City',
    data: Object.values(props.data.sales_by_city),
    backgroundColor: [
      'rgba(59, 130, 246, 0.8)',
      'rgba(16, 185, 129, 0.8)',
      'rgba(249, 115, 22, 0.8)',
    ],
    borderColor: [
      'rgb(59, 130, 246)',
      'rgb(16, 185, 129)',
      'rgb(249, 115, 22)',
    ],
    borderWidth: 2
  }]
}))

// Product Chart Data
const productChartData = computed(() => ({
  labels: Object.keys(props.data.sales_by_product_line),
  datasets: [{
    label: 'Sales by Product Line',
    data: Object.values(props.data.sales_by_product_line),
    backgroundColor: 'rgba(99, 102, 241, 0.8)',
    borderColor: 'rgb(99, 102, 241)',
    borderWidth: 2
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
    }
  },
  scales: {
    y: {
      beginAtZero: true
    }
  }
}

const pieChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'bottom'
    }
  }
}
</script>
