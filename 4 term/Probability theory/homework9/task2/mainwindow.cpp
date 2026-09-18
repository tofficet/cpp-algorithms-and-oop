#include "mainwindow.h"
#include <QVBoxLayout>
#include <QHBoxLayout>
#include <QGroupBox>
#include <QFileDialog>
#include <QMessageBox>
#include <cstdlib>

using namespace std;

MainWindow::WalkWidget::WalkWidget(QWidget* parent)
    : QWidget(parent)
    , m_position(0)
    , m_minVal(-10)
    , m_maxVal(10)
{
    setMinimumHeight(300);
    setStyleSheet("background-color: white; border: 1px solid gray;");
}

void MainWindow::WalkWidget::setPosition(double pos)
{
    m_position = pos;
    update();
}

void MainWindow::WalkWidget::setMinMax(double minVal, double maxVal)
{
    m_minVal = minVal;
    m_maxVal = maxVal;
    update();
}

void MainWindow::WalkWidget::paintEvent(QPaintEvent* event)
{
    Q_UNUSED(event);
    
    QPainter painter(this);
    painter.setRenderHint(QPainter::Antialiasing);
    
    int yCenter = height() / 2;
    
    painter.setPen(QPen(Qt::black, 2));
    painter.drawLine(30, yCenter, width() - 30, yCenter);
    
    painter.drawLine(width() - 30, yCenter, width() - 40, yCenter - 5);
    painter.drawLine(width() - 30, yCenter, width() - 40, yCenter + 5);
    painter.drawText(width() - 25, yCenter - 5, "x");
    
    double range = m_maxVal - m_minVal;
    if (range < 0.1) range = 0.1;
    
    auto toScreenX = [&](double x) -> int {
        return 30 + static_cast<int>((x - m_minVal) / range * (width() - 60));
    };
    
    painter.setPen(QPen(Qt::gray, 1, Qt::DashLine));
    for (int i = static_cast<int>(m_minVal); i <= static_cast<int>(m_maxVal); i++) {
        int x = toScreenX(i);
        if (x >= 30 && x <= width() - 30) {
            painter.drawLine(x, yCenter - 10, x, yCenter + 10);
            painter.drawText(x - 5, yCenter + 20, QString::number(i));
        }
    }
    
    int xPos = toScreenX(m_position);
    if (xPos >= 30 && xPos <= width() - 30) {
        painter.setBrush(Qt::red);
        painter.setPen(QPen(Qt::red, 2));
        painter.drawEllipse(xPos - 10, yCenter - 10, 20, 20);
        
        painter.setBrush(Qt::NoBrush);
        painter.setPen(QPen(Qt::red, 1, Qt::DotLine));
        painter.drawEllipse(xPos - 15, yCenter - 15, 30, 30);
    }
}

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , m_startPosition(0.0)
    , m_totalSteps(0)
    , m_currentPosition(0.0)
    , m_currentStep(0)
    , m_currentStepStartPos(0.0)
    , m_currentStepEndPos(0.0)
    , m_currentStepProgress(0.0)
    , m_isWalking(false)
{
    setupUI();
    
    m_animationTimer = new QTimer(this);
    m_animationTimer->setInterval(16);
    connect(m_animationTimer, &QTimer::timeout, this, &MainWindow::onAnimationTick);
}

MainWindow::~MainWindow() {}

void MainWindow::setupUI()
{
    setWindowTitle("Случайное блуждание точки на R");
    resize(900, 600);
    
    QWidget* central = new QWidget(this);
    QHBoxLayout* mainLayout = new QHBoxLayout(central);
    
    QWidget* leftPanel = new QWidget();
    leftPanel->setMaximumWidth(350);
    QVBoxLayout* leftLayout = new QVBoxLayout(leftPanel);
    
    QGroupBox* settingsGroup = new QGroupBox("Настройки блуждания");
    QVBoxLayout* settingsLayout = new QVBoxLayout(settingsGroup);
    
    QHBoxLayout* startLayout = new QHBoxLayout();
    startLayout->addWidget(new QLabel("Начальное положение:"));
    m_startPosEdit = new QLineEdit("0");
    startLayout->addWidget(m_startPosEdit);
    settingsLayout->addLayout(startLayout);
    
    QHBoxLayout* stepsLayout = new QHBoxLayout();
    stepsLayout->addWidget(new QLabel("Количество шагов:"));
    m_stepsEdit = new QLineEdit("5");
    stepsLayout->addWidget(m_stepsEdit);
    settingsLayout->addLayout(stepsLayout);
    
    QHBoxLayout* distLayout = new QHBoxLayout();
    distLayout->addWidget(new QLabel("Закон перемещения:"));
    m_stepDistLabel = new QLabel("не загружен");
    m_stepDistLabel->setStyleSheet("color: red;");
    distLayout->addWidget(m_stepDistLabel);
    settingsLayout->addLayout(distLayout);
    
    m_loadBtn = new QPushButton("Загрузить из файла");
    settingsLayout->addWidget(m_loadBtn);
    
    leftLayout->addWidget(settingsGroup);
    
    QGroupBox* controlGroup = new QGroupBox("Управление");
    QVBoxLayout* controlLayout = new QVBoxLayout(controlGroup);
    
    QHBoxLayout* btnsLayout = new QHBoxLayout();
    m_startBtn = new QPushButton("Старт");
    m_stopBtn = new QPushButton("Стоп");
    m_resetBtn = new QPushButton("Сброс");
    btnsLayout->addWidget(m_startBtn);
    btnsLayout->addWidget(m_stopBtn);
    btnsLayout->addWidget(m_resetBtn);
    controlLayout->addLayout(btnsLayout);
    
    leftLayout->addWidget(controlGroup);
    
    QGroupBox* infoGroup = new QGroupBox("Информация");
    QVBoxLayout* infoLayout = new QVBoxLayout(infoGroup);
    
    m_positionLabel = new QLabel("Текущая позиция: 0");
    m_stepLabel = new QLabel("Шаг: 0 / 0");
    m_statusLabel = new QLabel("Готов");
    infoLayout->addWidget(m_positionLabel);
    infoLayout->addWidget(m_stepLabel);
    infoLayout->addWidget(m_statusLabel);
    
    leftLayout->addWidget(infoGroup);
    
    QGroupBox* resultGroup = new QGroupBox("Результат");
    QVBoxLayout* resultLayout = new QVBoxLayout(resultGroup);
    
    m_resultText = new QTextEdit();
    m_resultText->setReadOnly(true);
    m_resultText->setMaximumHeight(200);
    resultLayout->addWidget(m_resultText);
    
    m_resultBtn = new QPushButton("Показать ДСВ конечных положений");
    resultLayout->addWidget(m_resultBtn);
    
    leftLayout->addWidget(resultGroup);
    leftLayout->addStretch();
    
    m_walkWidget = new WalkWidget(this);
    
    mainLayout->addWidget(leftPanel);
    mainLayout->addWidget(m_walkWidget, 1);
    central->setLayout(mainLayout);
    setCentralWidget(central);
    
    m_startBtn->setEnabled(false);
    m_stopBtn->setEnabled(false);
    m_resetBtn->setEnabled(false);
    m_resultBtn->setEnabled(false);
    
    connect(m_loadBtn, &QPushButton::clicked, this, &MainWindow::onLoadDistribution);
    connect(m_startBtn, &QPushButton::clicked, this, &MainWindow::onStart);
    connect(m_stopBtn, &QPushButton::clicked, this, &MainWindow::onStop);
    connect(m_resetBtn, &QPushButton::clicked, this, &MainWindow::onReset);
    connect(m_resultBtn, &QPushButton::clicked, this, &MainWindow::showResult);
}

void MainWindow::onLoadDistribution()
{
    QString filename = QFileDialog::getOpenFileName(this, 
        "Выберите файл с законом перемещения", 
        "", 
        "Текстовые файлы (*.txt);;Все файлы (*)");
    
    if (filename.isEmpty()) return;
    
    try {
        m_stepDistribution = DiscreteRandomVariable::loadFromFile(filename.toStdString());
        
        m_stepDistLabel->setText("загружен ✓");
        m_stepDistLabel->setStyleSheet("color: green;");
        
        m_resultText->append("Загружен закон перемещения\n");
        m_resultText->append(QString::fromStdString(m_stepDistribution.distributionTable()));
        m_resultText->append("\n");
        
        m_startBtn->setEnabled(true);
        m_resetBtn->setEnabled(true);
        m_statusLabel->setText("Закон загружен: " + filename);
        
    } catch (const exception& e) {
        QMessageBox::warning(this, "Ошибка", e.what());
        m_stepDistLabel->setText("ошибка загрузки");
        m_stepDistLabel->setStyleSheet("color: red;");
    }
}

void MainWindow::onStart()
{
    bool ok1, ok2;
    m_startPosition = m_startPosEdit->text().toDouble(&ok1);
    m_totalSteps = m_stepsEdit->text().toInt(&ok2);
    
    if (!ok1 || !ok2) {
        QMessageBox::warning(this, "Ошибка", "Некорректные параметры");
        return;
    }
    
    if (m_stepDistribution.isEmpty()) {
        QMessageBox::warning(this, "Ошибка", "Сначала загрузите закон перемещения");
        return;
    }
    
    if (m_totalSteps <= 0) {
        QMessageBox::warning(this, "Ошибка", "Количество шагов должно быть > 0");
        return;
    }
    
    m_currentPosition = m_startPosition;
    m_currentStep = 0;
    m_currentStepProgress = 1.0;
    m_stepValues.clear();
    
    for (int i = 0; i < m_totalSteps; i++) {
        auto table = m_stepDistribution.getTable();
        double randVal = static_cast<double>(rand()) / RAND_MAX;
        double cumProb = 0.0;
        double step = 0.0;
        
        for (const auto& [val, prob] : table) {
            cumProb += prob;
            if (randVal <= cumProb) {
                step = val;
                break;
            }
        }
        m_stepValues.push_back(step);
    }
    
    m_walkWidget->setPosition(m_currentPosition);
    m_walkWidget->setMinMax(m_startPosition - 5, m_startPosition + 5);
    updatePositionDisplay();
    
    m_isWalking = true;
    m_animationTimer->start();
    
    m_startBtn->setEnabled(false);
    m_stopBtn->setEnabled(true);
    m_resetBtn->setEnabled(true);
    m_resultBtn->setEnabled(false);
    m_loadBtn->setEnabled(false);
    
    m_stepLabel->setText(QString("Шаг: %1 / %2").arg(m_currentStep).arg(m_totalSteps));
    m_statusLabel->setText("Моделирование запущено");
    
    startNextStep();
}

void MainWindow::startNextStep()
{
    if (m_currentStep >= m_totalSteps) {
        onStop();
        calculateResultDistribution();
        m_resultBtn->setEnabled(true);
        m_statusLabel->setText("Моделирование завершено");
        return;
    }
    
    m_currentStepStartPos = m_currentPosition;
    m_currentStepEndPos = m_currentPosition + m_stepValues[m_currentStep];
    m_currentStepProgress = 0.0;
    m_stepStartTime = chrono::steady_clock::now();
}

void MainWindow::onStop()
{
    m_isWalking = false;
    m_animationTimer->stop();
    
    m_startBtn->setEnabled(true);
    m_stopBtn->setEnabled(false);
    m_loadBtn->setEnabled(true);
    
    m_statusLabel->setText("Моделирование остановлено");
}

void MainWindow::onReset()
{
    onStop();
    
    m_currentPosition = m_startPosition;
    m_currentStep = 0;
    m_stepValues.clear();
    m_currentStepProgress = 1.0;
    
    m_walkWidget->setPosition(m_currentPosition);
    m_walkWidget->setMinMax(m_startPosition - 5, m_startPosition + 5);
    updatePositionDisplay();
    m_stepLabel->setText(QString("Шаг: %1 / %2").arg(m_currentStep).arg(m_totalSteps));
    m_resultText->clear();
    m_resultBtn->setEnabled(false);
    
    m_statusLabel->setText("Сброшено");
}

void MainWindow::onAnimationTick()
{
    if (!m_isWalking) return;
    
    if (m_currentStepProgress >= 1.0 && m_currentStep < m_totalSteps) {
        m_currentStep++;
        startNextStep();
        m_stepLabel->setText(QString("Шаг: %1 / %2").arg(m_currentStep).arg(m_totalSteps));
    }
    
    if (m_currentStepProgress < 1.0 && m_currentStep < m_totalSteps) {
        auto now = chrono::steady_clock::now();
        auto elapsed = chrono::duration_cast<chrono::milliseconds>(now - m_stepStartTime).count();
        
        m_currentStepProgress = min(1.0, elapsed / 1000.0);
        
        m_currentPosition = m_currentStepStartPos + 
            (m_currentStepEndPos - m_currentStepStartPos) * m_currentStepProgress;
        
        m_walkWidget->setPosition(m_currentPosition);
        updatePositionDisplay();
        
        double minVal = m_walkWidget->getMinVal();
        double maxVal = m_walkWidget->getMaxVal();
        if (m_currentPosition < minVal) {
            m_walkWidget->setMinMax(m_currentPosition - 2, maxVal);
        }
        if (m_currentPosition > maxVal) {
            m_walkWidget->setMinMax(minVal, m_currentPosition + 2);
        }
    }
    
    if (m_currentStepProgress >= 1.0 && m_currentStep >= m_totalSteps && m_isWalking) {
        onStop();
        calculateResultDistribution();
        m_resultBtn->setEnabled(true);
        m_statusLabel->setText("Моделирование завершено");
    }
}

void MainWindow::updatePositionDisplay()
{
    m_positionLabel->setText(QString("Текущая позиция: %1").arg(m_currentPosition, 0, 'f', 4));
}

void MainWindow::calculateResultDistribution()
{
    if (m_stepDistribution.isEmpty()) return;
    
    DiscreteRandomVariable result = m_stepDistribution;
    
    for (int i = 1; i < m_totalSteps; i++) {
        result = result + m_stepDistribution;
    }
    
    auto table = result.getTable();
    vector<pair<double, double>> shiftedTable;
    for (const auto& [val, prob] : table) {
        shiftedTable.emplace_back(val + m_startPosition, prob);
    }
    
    m_resultDistribution = DiscreteRandomVariable(shiftedTable);
}

void MainWindow::showResult()
{
    if (m_resultDistribution.isEmpty()) {
        QMessageBox::warning(this, "Ошибка", "Сначала завершите моделирование");
        return;
    }
    
    QString text;
    text += "Распределение конечных положений\n";
    text += QString::fromStdString(m_resultDistribution.distributionTable());
    
    m_resultText->setText(text);
}